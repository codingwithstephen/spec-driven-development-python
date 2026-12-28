"""Written for this lesson: yen were added, but the old rules are still in here."""
import re
import sqlite3

from splitit.core import settle_up, split_bill

SCHEMA = """
CREATE TABLE IF NOT EXISTS groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS members (group_id INTEGER NOT NULL, name TEXT NOT NULL, PRIMARY KEY (group_id, name));
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY, group_id INTEGER NOT NULL, paid_by TEXT NOT NULL, description TEXT NOT NULL,
    total_cents INTEGER NOT NULL, currency TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS shares (
    expense_id INTEGER NOT NULL, group_id INTEGER NOT NULL, member TEXT NOT NULL, cents INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY, group_id INTEGER NOT NULL, paid_by TEXT NOT NULL, paid_to TEXT NOT NULL,
    cents INTEGER NOT NULL, currency TEXT NOT NULL
);
"""


def check(currency):
    if currency not in ("EUR", "JPY"):
        raise ValueError(f"{currency!r} is not a currency we know")


def parse_money(text, currency):
    check(currency)
    match = re.fullmatch(r"(\d+)(?:\.(\d{1,2}))?", text)
    if not match:
        raise ValueError(f"{text!r} is not an amount")
    return int(match[1]) * 100 + int((match[2] or "").ljust(2, "0"))


def format_money(cents, currency):
    return f"{cents / 100:.2f} {currency}"


def open_store(path):
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    return db


def member_names(db, group_id):
    return [name for (name,) in db.execute("SELECT name FROM members WHERE group_id = ? ORDER BY rowid", (group_id,))]


def create_group(db, name, members):
    with db:
        group_id = db.execute("INSERT INTO groups (name) VALUES (?)", (name,)).lastrowid
        db.executemany("INSERT INTO members VALUES (?, ?)", [(group_id, m) for m in members])
    return group_id


def add_expense(db, group_id, description, total_cents, currency, paid_by, shared_by=None):
    check(currency)
    shares = split_bill(total_cents, shared_by or member_names(db, group_id))
    with db:
        expense_id = db.execute(
            "INSERT INTO expenses (group_id, paid_by, description, total_cents, currency) VALUES (?, ?, ?, ?, ?)",
            (group_id, paid_by, description, total_cents, currency)).lastrowid
        db.executemany("INSERT INTO shares VALUES (?, ?, ?, ?)",
                       [(expense_id, group_id, name, cents) for name, cents in shares.items()])
    return expense_id


def expenses(db, group_id):
    return db.execute("SELECT id, description, total_cents, currency, paid_by FROM expenses "
                      "WHERE group_id = ? ORDER BY id", (group_id,)).fetchall()


def record_payment(db, group_id, paid_by, paid_to, cents, currency):
    check(currency)
    with db:
        db.execute("INSERT INTO payments (group_id, paid_by, paid_to, cents, currency) VALUES (?, ?, ?, ?, ?)",
                   (group_id, paid_by, paid_to, cents, currency))


def currencies(db, group_id):
    return [c for (c,) in db.execute("SELECT DISTINCT currency FROM expenses WHERE group_id = ? ORDER BY 1", (group_id,))]


def balances(db, group_id, currency):
    left = dict.fromkeys(member_names(db, group_id), 0)
    for name, cents in db.execute(
            "SELECT paid_by, total_cents FROM expenses WHERE group_id = ? AND currency = ?", (group_id, currency)):
        left[name] += cents
    for name, cents in db.execute("SELECT member, cents FROM shares WHERE group_id = ?", (group_id,)):
        left[name] -= cents
    for payer, payee, cents in db.execute(
            "SELECT paid_by, paid_to, cents FROM payments WHERE group_id = ? AND currency = ?", (group_id, currency)):
        left[payer] += cents
        left[payee] -= cents
    return left


def settle(db, group_id, currency):
    return settle_up(balances(db, group_id, currency))
