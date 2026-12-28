"""Written for this lesson: a smaller plan that still saves each balance."""
import sqlite3

from splitit_core import split_bill

SCHEMA = """
CREATE TABLE IF NOT EXISTS groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS members (
    group_id INTEGER NOT NULL REFERENCES groups (id),
    name     TEXT    NOT NULL,
    balance  INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (group_id, name)
);
CREATE TABLE IF NOT EXISTS expenses (
    id          INTEGER PRIMARY KEY,
    group_id    INTEGER NOT NULL REFERENCES groups (id),
    paid_by     TEXT    NOT NULL,
    description TEXT    NOT NULL,
    total_cents INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS shares (
    expense_id INTEGER NOT NULL REFERENCES expenses (id) ON DELETE CASCADE,
    group_id   INTEGER NOT NULL,
    member     TEXT    NOT NULL,
    cents      INTEGER NOT NULL,
    FOREIGN KEY (group_id, member) REFERENCES members (group_id, name)
);
"""


def open_store(path):
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    return db


def create_group(db, name, members):
    if not name or not members or len(set(members)) != len(members):
        raise ValueError("a group needs a name and unique members")
    group_id = db.execute("INSERT INTO groups (name) VALUES (?)", (name,)).lastrowid
    db.executemany("INSERT INTO members (group_id, name) VALUES (?, ?)", [(group_id, m) for m in members])
    db.commit()
    return group_id


def add_expense(db, group_id, description, total_cents, paid_by, shared_by=None):
    members = list(balances(db, group_id))
    shares = split_bill(total_cents, members if shared_by is None else shared_by)
    if not description or total_cents == 0 or not {paid_by, *shares} <= set(members):
        raise ValueError("needs a description, a total above 0 and people from the group")
    expense_id = db.execute(
        "INSERT INTO expenses (group_id, paid_by, description, total_cents) VALUES (?, ?, ?, ?)",
        (group_id, paid_by, description, total_cents)).lastrowid
    change = "UPDATE members SET balance = balance + ? WHERE group_id = ? AND name = ?"
    db.execute(change, (total_cents, group_id, paid_by))
    for name, cents in shares.items():
        db.execute("INSERT INTO shares VALUES (?, ?, ?, ?)", (expense_id, group_id, name, cents))
        db.execute(change, (-cents, group_id, name))
    db.commit()
    return expense_id


def expenses(db, group_id):
    return db.execute("SELECT id, description, total_cents, paid_by FROM expenses "
                      "WHERE group_id = ? ORDER BY id", (group_id,)).fetchall()


def delete_expense(db, expense_id):
    db.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    db.commit()


def balances(db, group_id):
    return dict(db.execute("SELECT name, balance FROM members WHERE group_id = ? ORDER BY rowid", (group_id,)))
