import importlib
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
VERSIONS = {"starter": "starter.store", "solution": "solution.store", "r9": "solution.store_r9",
            "half-changed": "demo.half_changed_store"}


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)
    parser.addoption("--r9", action="store_true", help="also run the module project tests")


@pytest.fixture
def store(request):
    return importlib.import_module(VERSIONS[request.config.getoption("--version-under-test")])


@pytest.fixture
def trip(store, tmp_path):
    """Ana paid 9000 cents and Ben paid 5001 yen, both shared by three."""
    db = store.open_store(tmp_path / "new.db")
    group = store.create_group(db, "Trip", ["Ana", "Ben", "Cy"])
    store.add_expense(db, group, "Dinner", 9000, "EUR", "Ana")
    store.add_expense(db, group, "Sushi", 5001, "JPY", "Ben")
    return db, group


@pytest.fixture
def old_file(tmp_path):
    path = tmp_path / "old.db"
    db = sqlite3.connect(path)
    db.executescript((ROOT / "tests" / "old_file.sql").read_text())
    db.close()
    return path
