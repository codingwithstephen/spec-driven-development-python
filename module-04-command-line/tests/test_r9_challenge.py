"""Module project: record a payment from the command line (R9)."""
import pytest


@pytest.fixture(autouse=True)
def only_when_asked(request):
    if not request.config.getoption("--r9"):
        pytest.skip("add --r9 to run the module project tests")


@pytest.fixture
def trip(run):
    run("new", "Trip", "Ana", "Ben", "Cy")
    run("add", "1", "Dinner", "90.00", "Ana")
    return run


def test_r9_paid_records_a_payment(trip):
    assert trip("paid", "1", "Ben", "Ana", "12.50") == (0, ["Ben paid Ana 12.50"], [])
    assert trip("balances", "1")[1] == ["Ana  47.50", "Ben  -17.50", "Cy  -30.00"]


def test_r9_paying_everyone_back_settles_the_group(trip):
    trip("paid", "1", "Ben", "Ana", "30")
    trip("paid", "1", "Cy", "Ana", "30")
    assert trip("settle", "1")[1] == ["Everyone is settled up"]


def test_r9_mistakes_follow_r6(trip):
    for words in ("paid 1 Ben Ben 5", "paid 1 Zed Ana 5", "paid 1 Ben Ana 0", "paid 1 Ben Ana 1.005", "paid 9 Ben Ana 5"):
        code, printed, errors = trip(*words.split())
        assert (code, printed, len(errors)) == (2, [], 1), words
    assert trip("balances", "1")[1] == ["Ana  60.00", "Ben  -30.00", "Cy  -30.00"]
