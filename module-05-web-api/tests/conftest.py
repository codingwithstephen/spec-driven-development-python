import importlib
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).parent.parent))
VERSIONS = {"starter": "starter.app", "solution": "solution.app", "r9": "solution.app_r9",
            "weak-context": "demo.weak_context_app"}


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)
    parser.addoption("--r9", action="store_true", help="also run the module project tests")


@pytest.fixture
def api(request, tmp_path):
    module = importlib.import_module(VERSIONS[request.config.getoption("--version-under-test")])
    return TestClient(module.create_app(tmp_path / "test.db"), raise_server_exceptions=False)


@pytest.fixture
def trip(api):
    """A group with one dinner: Ana paid 9000 for Ana, Ben and Cy."""
    api.post("/groups", json={"name": "Trip", "members": ["Ana", "Ben", "Cy"]})
    api.post("/groups/1/expenses", json={"description": "Dinner", "total_cents": 9000, "paid_by": "Ana"})
    return api
