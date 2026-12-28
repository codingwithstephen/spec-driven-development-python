"""SplitIt before this change: everything is in euros. Change CHANGES.md and the tests first, then this file."""
import re
import sqlite3
from pathlib import Path

from splitit.core import settle_up, split_bill

SCHEMA = Path(__file__).parent / "migrations" / "001_start.sql"


def parse_money(text):
    match = re.fullmatch(r"(\d+)(?:\.(\d{1,2}))?", text, re.ASCII)
    if not match:
        raise ValueError(f"{text!r} is not an amount like 19.99")
    return int(match[1]) * 100 + int((match[2] or "").ljust(2, "0"))


def format_money(cents):
    sign = "-" if cents < 0 else ""
    return f"{sign}{abs(cents) // 100}.{abs(cents) % 100:02}"


def open_store(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA.read_text())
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


def add_expense(db, group_id, description, total_cents, paid_by, shared_by=None):
    members = member_names(db, group_id)
    shares = split_bill(total_cents, members if shared_by is None else shared_by)
    if not description or total_cents == 0 or not {paid_by, *shares} <= set(members):
        raise ValueError("needs a description, a total above 0 and people from the group")

    with db:
        expense_id = db.execute(
            "INSERT INTO expenses (group_id, paid_by, description, total_cents) VALUES (?, ?, ?, ?)",
            (group_id, paid_by, description, total_cents)).lastrowid
        db.executemany("INSERT INTO shares VALUES (?, ?, ?, ?)",
                       [(expense_id, group_id, name, cents) for name, cents in shares.items()])
    return expense_id


def expenses(db, group_id):
    return db.execute("SELECT id, description, total_cents, paid_by FROM expenses "
                      "WHERE group_id = ? ORDER BY id", (group_id,)).fetchall()


def delete_expense(db, expense_id):
    with db:
        db.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))


def record_payment(db, group_id, paid_by, paid_to, cents):
    if type(cents) is not int:
        raise TypeError("cents must be an int")
    if cents <= 0 or paid_by == paid_to or not {paid_by, paid_to} <= set(member_names(db, group_id)):
        raise ValueError("needs two different members and an amount above 0")
    with db:
        db.execute("INSERT INTO payments (group_id, paid_by, paid_to, cents) VALUES (?, ?, ?, ?)",
                   (group_id, paid_by, paid_to, cents))


def balances(db, group_id):
    return dict(db.execute("""
        SELECT name,
               (SELECT COALESCE(SUM(total_cents), 0) FROM expenses e
                 WHERE e.group_id = m.group_id AND e.paid_by = m.name)
             - (SELECT COALESCE(SUM(cents), 0) FROM shares s
                 WHERE s.group_id = m.group_id AND s.member = m.name)
             + (SELECT COALESCE(SUM(cents), 0) FROM payments p
                 WHERE p.group_id = m.group_id AND p.paid_by = m.name)
             - (SELECT COALESCE(SUM(cents), 0) FROM payments p
                 WHERE p.group_id = m.group_id AND p.paid_to = m.name)
          FROM members m WHERE group_id = ? ORDER BY rowid""", (group_id,)))


def settle(db, group_id):
    return settle_up(balances(db, group_id))
