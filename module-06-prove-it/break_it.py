"""Do your tests notice when SplitIt is broken?

Runs a test file against the real code, then once against each file in planted/.
Usage: python break_it.py starter/test_rules.py
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
tests = sys.argv[1] if len(sys.argv) > 1 else "starter/test_rules.py"


def failures(version):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--tb=no", tests],
        cwd=ROOT, capture_output=True, text=True, env=os.environ | {"SPLITIT_UNDER_TEST": str(version)})
    if result.returncode > 1:
        sys.exit(f"{tests} did not run:\n{result.stdout}{result.stderr}")
    return [line.split("::")[1].split(" ")[0] for line in result.stdout.splitlines() if line.startswith("FAILED")]


if wrong := failures(ROOT / "splitit" / "core.py"):
    sys.exit(f"These tests fail on the real code, so fix them first: {', '.join(wrong)}")
print("real code  all tests pass")

bugs = sorted((ROOT / "planted").glob("bug_*.py"))
caught = 0
for bug in bugs:
    noticed = failures(bug)
    caught += bool(noticed)
    print(f"{bug.stem:<10} " + (f"caught by {', '.join(noticed)}" if noticed else "MISSED"))
print(f"\n{caught} of {len(bugs)} planted bugs caught")
sys.exit(0 if caught == len(bugs) else 1)
