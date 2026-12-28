"""The kind of test an assistant writes for its own code: it checks the easy case and passes."""
from vague_version import split_bill


def test_splits_evenly():
    assert split_bill(90, ["Ana", "Ben", "Cy"]) == {"Ana": 30.0, "Ben": 30.0, "Cy": 30.0}
