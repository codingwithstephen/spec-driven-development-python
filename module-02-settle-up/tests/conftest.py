import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
VERSIONS = {
    "starter": ROOT / "starter" / "settle_up.py",
    "solution": ROOT / "solution" / "settle_up.py",
    "r9": ROOT / "solution" / "settle_up_r9.py",
    "confident": ROOT / "demo" / "confident_version.py",
}


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)
    parser.addoption("--r9", action="store_true", help="also run the module project tests")


@pytest.fixture
def settle_up(request):
    path = VERSIONS[request.config.getoption("--version-under-test")]
    spec = importlib.util.spec_from_file_location("under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.settle_up


@pytest.fixture
def run_with_time_limit(request):
    """Run the version under test in its own process, so code that never stops can be caught."""
    path = VERSIONS[request.config.getoption("--version-under-test")]

    def run(balances, seconds=2):
        code = (
            f"import runpy; settle_up = runpy.run_path({str(path)!r})['settle_up']\n"
            f"try:\n    settle_up({balances!r}); print('returned')\n"
            "except Exception as error:\n    print(type(error).__name__)"
        )
        try:
            result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=seconds)
        except subprocess.TimeoutExpired:
            return "never stopped"
        return result.stdout.strip()

    return run
