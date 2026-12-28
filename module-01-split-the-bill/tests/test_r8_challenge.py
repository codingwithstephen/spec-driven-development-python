"""Module project: these pass only after you add R8 to the spec and the code."""
import pytest

FRIENDS = ["Ana", "Ben", "Cy"]


@pytest.fixture(autouse=True)
def only_when_asked(request):
    if not request.config.getoption("--r8"):
        pytest.skip("add --r8 when you start the module project")


def test_r8_caller_chooses_who_pays_the_extra_cent_first(split_bill):
    assert list(split_bill(10000, FRIENDS, first=1).values()) == [3333, 3334, 3333]
    assert list(split_bill(2, FRIENDS, first=2).values()) == [1, 0, 1]


def test_r8_wraps_around_and_defaults_to_the_first_person(split_bill):
    assert split_bill(10000, FRIENDS, first=3) == split_bill(10000, FRIENDS)


def test_r8_is_fair_over_time(split_bill):
    paid = {name: 0 for name in FRIENDS}
    for bill in range(3):
        for name, share in split_bill(10000, FRIENDS, first=bill).items():
            paid[name] += share
    assert set(paid.values()) == {10000}
