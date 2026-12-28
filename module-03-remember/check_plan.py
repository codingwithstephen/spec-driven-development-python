"""List every column in a schema with the requirement it names in its comment.

It only checks that a label is there and exists in SPEC.md. Whether the label is true is your job.
"""
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).parent
path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "starter" / "schema.sql"
sql = path.read_text()
known = set(re.findall(r"\*\*(R\d+)\*\*", (ROOT / "SPEC.md").read_text()))

labels, table = {}, None
for line in sql.splitlines():
    if start := re.match(r"\s*CREATE TABLE (?:IF NOT EXISTS )?(\w+)", line, re.I):
        table = start[1]
    elif table and (column := re.match(r"\s*(\w+)", line)):
        comment = line.partition("--")[2]
        labels[table, column[1]] = [r for r in re.findall(r"\bR\d+\b", comment) if r in known]

db = sqlite3.connect(":memory:")
db.executescript(sql)
total = missing = 0
for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid").fetchall():
    columns = [row[1] for row in db.execute(f"PRAGMA table_info({table})")]
    unasked = [c for c in columns if not labels.get((table, c))]
    total += len(columns)
    missing += len(unasked)
    print(f"{table:<12} {len(columns):>2} columns   " + ("no requirement: " + ", ".join(unasked) if unasked else "ok"))
print(f"\n{total} columns, {missing} with no requirement")
sys.exit(1 if missing or not total else 0)
