"""List the lines that still use a word retired in CHANGES.md.

A hit is a place to look, not always a mistake. No hits doesn't prove that every old rule is gone.
"""
import re
import sys
from pathlib import Path

changes = (Path(__file__).parent / "CHANGES.md").read_text()
retired = re.findall(r"`([^`]+)`", changes.split("## Retired words")[1])
hits = 0
for number, line in enumerate(Path(sys.argv[1]).read_text().splitlines(), 1):
    if words := [word for word in retired if word in line]:
        hits += 1
        print(f"line {number:<4} {', '.join(words):<14} {line.strip()[:72]}")
print(f"\n{hits} lines still use a retired word")
sys.exit(1 if hits else 0)
