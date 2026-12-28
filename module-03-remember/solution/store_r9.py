import sqlite3
from pathlib import Path

from splitit_core import split_bill

SCHEMA = Path(__file__).with_name("schema_r9.sql")


def open_store(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")                       # D4: R7, R8
    db.executescript(SCHEMA.read_text())                         # R2
    return db


def member_names(db, group_id):
    rows = db.execute("SELECT name FROM members WHERE group_id = ? ORDER BY rowid", (group_id,))
    return [name for (name,) in rows]


def create_group(db, name, members):
    if not name or not members or len(set(members)) != len(members):   # R1
        raise ValueError("a group needs a name and unique members")
    with db:
        group_id = db.execute("INSERT INTO groups (name) VALUES (?)", (name,)).lastrowid
        db.executemany("INSERT INTO members VALUES (?, ?)", [(group_id, m) for m in members])
    return group_id


def add_expense(db, group_id, description, total_cents, paid_by, shared_by=None):
    members = member_names(db, group_id)
    shares = split_bill(total_cents, members if shared_by is None else shared_by)   # R4
    if not description or total_cents == 0 or not {paid_by, *shares} <= set(members):   # R3
        raise ValueError("needs a description, a total above 0 and people from the group")

    with db:                                                     # D5: R6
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
        db.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))   # R7: shares go too


def record_payment(db, group_id, paid_by, paid_to, cents):       # R9
    if type(cents) is not int:
        raise TypeError("cents must be an int")
    if cents <= 0 or paid_by == paid_to or not {paid_by, paid_to} <= set(member_names(db, group_id)):
        raise ValueError("needs two different members and an amount above 0")
    with db:
        db.execute("INSERT INTO payments (group_id, paid_by, paid_to, cents) VALUES (?, ?, ?, ?)",
                   (group_id, paid_by, paid_to, cents))


def balances(db, group_id):                                      # D2: R5, R9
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
