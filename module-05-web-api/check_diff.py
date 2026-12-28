"""Compare a diff with the limits in CONTEXT.md. Usage: git diff | python check_diff.py"""
import re
import sys
from pathlib import Path

context = (Path(__file__).parent / "CONTEXT.md").read_text()
allowed = re.findall(r"`([^`]+)`", re.search(r"Change only:(.*)", context)[1])
diff = Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else sys.stdin.read()

outside = 0
for part in re.split(r"^diff --git ", diff, flags=re.M)[1:]:
    name = re.match(r"a/(\S+) b/(\S+)", part)[2]
    lines = [line for line in part.splitlines() if re.match(r"[+-](?!\+\+|--)", line)]
    ok = name in allowed
    outside += not ok
    print(f"{'ok      ' if ok else 'OUTSIDE '} {name}")
    for line in [] if ok else lines:
        print(f"           {line}")
print(f"\n{outside} files outside the limits")
sys.exit(1 if outside else 0)
