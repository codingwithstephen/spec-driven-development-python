import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
VERSIONS = {"starter": "starter.cli", "solution": "solution.cli", "r9": "solution.cli_r9", "big-task": "demo.one_big_task"}


def pytest_addoption(parser):
    parser.addoption("--version-under-test", default="starter", choices=VERSIONS)
    parser.addoption("--r9", action="store_true", help="also run the module project tests")


@pytest.fixture
def cli(request):
    return importlib.import_module(VERSIONS[request.config.getoption("--version-under-test")])


@pytest.fixture
def run(cli, tmp_path, capsys):
    """Run one command. Returns (exit code, lines printed, lines of errors)."""
    def run(*words, file="test.db"):
        try:
            code = cli.main(["--file", str(tmp_path / file), *words])
        except SystemExit as stop:
            code = stop.code
        printed = capsys.readouterr()
        return code, printed.out.splitlines(), printed.err.splitlines()
    return run
