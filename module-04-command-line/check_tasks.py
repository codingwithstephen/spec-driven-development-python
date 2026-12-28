"""Compare a task list with SPEC.md: rules nobody owns, tasks with no check, tasks that are too big."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "TASKS.md"
rules = re.findall(r"\*\*(R\d+)\*\*", (ROOT / "SPEC.md").read_text())
owned, problems = set(), []

for line in path.read_text().splitlines():
    if not re.match(r"\| T\d+ \|", line):
        continue
    task, outcome, named, check = [cell.strip() for cell in line.strip().strip("|").split("|")]
    named = re.findall(r"R\d+", named)
    owned.update(named)
    print(f"{task}  {outcome}  ({', '.join(named)})")
    if not check:
        problems.append(f"{task} has no check")
    if len(named) > 2:
        problems.append(f"{task} covers {len(named)} rules: split it")

problems += [f"{rule} has no task" for rule in rules if rule not in owned]
print()
print("\n".join(problems) or "every rule has a task, and every task has a check")
sys.exit(1 if problems else 0)
