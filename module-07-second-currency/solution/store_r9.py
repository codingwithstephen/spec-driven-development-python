import re
import sqlite3
from pathlib import Path

from splitit.core import settle_up, split_bill

DECIMALS = {"EUR": 2, "JPY": 0, "KWD": 3}                        # R1, R2, R3, R9
MIGRATIONS = Path(__file__).parent / "migrations"


def decimals_of(currency):
    if currency not in DECIMALS:                                 # R1
        raise ValueError(f"{currency!r} is not one of {', '.join(DECIMALS)}")
    return DECIMALS[currency]


def parse_money(text, currency):                                 # R2
    decimals = decimals_of(currency)
    match = re.fullmatch(r"(\d+)(?:\.(\d+))?", text, re.ASCII)
    if not match or len(match[2] or "") > decimals:
        raise ValueError(f"{text!r} is not an amount in {currency}")
    return int(match[1] + (match[2] or "").ljust(decimals, "0"))


def format_money(amount, currency):                              # R3
    decimals = decimals_of(currency)
    digits = str(abs(amount)).rjust(decimals + 1, "0")
    split_at = len(digits) - decimals
    number = digits[:split_at] + ("." + digits[split_at:] if decimals else "")
    return f"{'-' if amount < 0 else ''}{number} {currency}"


def open_store(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    done = db.execute("PRAGMA user_version").fetchone()[0]       # R7
    for step in sorted(MIGRATIONS.glob("*.sql")):                # R6
        if int(step.name[:3]) > done:
            db.executescript(step.read_text())
    return db


def member_names(db, group_id):
    rows = db.execute("SELECT name FROM members WHERE group_id = ? ORDER BY rowid", (group_id,))
    return [name for (name,) in rows]


def create_group(db, name, members):
    if not name or not members or len(set(members)) != len(members):
        raise ValueError("a group needs a name and unique members")
    with db:
        group_id = db.execute("INSERT INTO groups (name) VALUES (?)", (name,)).lastrowid
        db.executemany("INSERT INTO members VALUES (?, ?)", [(group_id, m) for m in members])
    return group_id


def add_expense(db, group_id, description, amount, currency, paid_by, shared_by=None):
    decimals_of(currency)                                        # R1
    members = member_names(db, group_id)
    shares = split_bill(amount, members if shared_by is None else shared_by)
    if not description or amount == 0 or not {paid_by, *shares} <= set(members):
        raise ValueError("needs a description, an amount above 0 and people from the group")
    with db:
        expense_id = db.execute(
            "INSERT INTO expenses (group_id, paid_by, description, amount, currency) VALUES (?, ?, ?, ?, ?)",
            (group_id, paid_by, description, amount, currency)).lastrowid
        db.executemany("INSERT INTO shares (expense_id, group_id, member, amount) VALUES (?, ?, ?, ?)",
                       [(expense_id, group_id, name, share) for name, share in shares.items()])
    return expense_id


def expenses(db, group_id):
    return db.execute("SELECT id, description, amount, currency, paid_by FROM expenses "
                      "WHERE group_id = ? ORDER BY id", (group_id,)).fetchall()


def delete_expense(db, expense_id):
    with db:
        db.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))


def record_payment(db, group_id, paid_by, paid_to, amount, currency):
    decimals_of(currency)                                        # R1
    if type(amount) is not int:
        raise TypeError("amount must be an int")
    if amount <= 0 or paid_by == paid_to or not {paid_by, paid_to} <= set(member_names(db, group_id)):
        raise ValueError("needs two different members and an amount above 0")
    with db:
        db.execute("INSERT INTO payments (group_id, paid_by, paid_to, amount, currency) VALUES (?, ?, ?, ?, ?)",
                   (group_id, paid_by, paid_to, amount, currency))


def currencies(db, group_id):
    rows = db.execute("SELECT currency FROM expenses WHERE group_id = :group "
                      "UNION SELECT currency FROM payments WHERE group_id = :group ORDER BY 1", {"group": group_id})
    return [currency for (currency,) in rows]


def balances(db, group_id, currency):                            # R4, R8
    decimals_of(currency)
    left = dict.fromkeys(member_names(db, group_id), 0)
    where = {"group": group_id, "currency": currency}
    for name, amount in db.execute("""
            SELECT paid_by, amount FROM expenses WHERE group_id = :group AND currency = :currency
            UNION ALL
            SELECT member, -s.amount FROM shares s JOIN expenses e ON e.id = s.expense_id
             WHERE e.group_id = :group AND e.currency = :currency
            UNION ALL
            SELECT paid_by, amount FROM payments WHERE group_id = :group AND currency = :currency
            UNION ALL
            SELECT paid_to, -amount FROM payments WHERE group_id = :group AND currency = :currency""", where):
        left[name] += amount
    return left


def settle(db, group_id, currency):                              # R5
    return settle_up(balances(db, group_id, currency))
