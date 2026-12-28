import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
VERSIONS = {
    "starter": ROOT / "starter" / "store.py",
    "solution": ROOT / "solution" / "store.py",
    "r9": ROOT / "solution" / "store_r9.py",
    "saved-balance": ROOT / "demo" / "saved_balance_store.py",
}


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)
    parser.addoption("--r9", action="store_true", help="also run the module project tests")


@pytest.fixture
def store(request):
    path = VERSIONS[request.config.getoption("--version-under-test")]
    spec = importlib.util.spec_from_file_location("under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def path(tmp_path):
    return tmp_path / "splitit.db"
