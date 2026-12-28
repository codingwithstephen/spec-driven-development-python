import importlib
import os
import shutil
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
VERSIONS = {"starter": "starter", "solution": "solution", "looks-done": "demo.looks_done"}
PASSWORD = "correct horse battery"


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)


@pytest.fixture
def under_test(request):
    return VERSIONS[request.config.getoption("--version-under-test")]


@pytest.fixture
def app_module(under_test):
    return importlib.import_module(under_test + ".app")


@pytest.fixture
def release(under_test, monkeypatch):
    monkeypatch.setitem(os.environ, "SPLITIT_PASSWORD", PASSWORD)
    monkeypatch.setitem(os.environ, "SPLITIT_APP", under_test + ".app")
    return importlib.import_module(under_test + ".release")


@pytest.fixture
def data(tmp_path):
    return tmp_path / "test.db"


@pytest.fixture
def site(app_module, data):
    """A visitor who knows the password."""
    client = TestClient(app_module.create_app(data, PASSWORD, "v7"), raise_server_exceptions=False)
    client.auth = ("friend", PASSWORD)
    return client


@pytest.fixture
def stranger(app_module, data):
    return TestClient(app_module.create_app(data, PASSWORD, "v7"), raise_server_exceptions=False)


@pytest.fixture
def source(under_test, tmp_path):
    """A copy of the project that a test can ship, or break first."""
    folder = tmp_path / "source"
    folder.mkdir()
    shutil.copy(ROOT / "serve.py", folder)
    for name in ("splitit", under_test.split(".")[0]):
        shutil.copytree(ROOT / name, folder / name, ignore=shutil.ignore_patterns("__pycache__"))
    return folder
