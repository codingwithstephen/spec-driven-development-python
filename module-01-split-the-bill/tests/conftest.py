import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
VERSIONS = {
    "starter": ROOT / "starter" / "split_bill.py",
    "solution": ROOT / "solution" / "split_bill.py",
    "r8": ROOT / "solution" / "split_bill_r8.py",
    "vague": ROOT / "demo" / "vague_version.py",
}


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)
    parser.addoption("--r8", action="store_true", help="also run the module project tests")


@pytest.fixture
def split_bill(request):
    path = VERSIONS[request.config.getoption("--version-under-test")]
    spec = importlib.util.spec_from_file_location("under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.split_bill
