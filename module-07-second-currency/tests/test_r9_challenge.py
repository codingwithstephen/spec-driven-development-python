"""Module project: a currency with 3 decimals, the Kuwaiti dinar (R9)."""
import pytest


@pytest.fixture(autouse=True)
def only_when_asked(request):
    if not request.config.getoption("--r9"):
        pytest.skip("add --r9 to run the module project tests")


def test_r9_dinars_have_three_decimals(store):
    assert [store.parse_money(text, "KWD") for text in ("1.234", "1.2", "1")] == [1234, 1200, 1000]
    assert [store.format_money(amount, "KWD") for amount in (1234, 5, -5)] == ["1.234 KWD", "0.005 KWD", "-0.005 KWD"]


def test_r9_four_decimals_is_a_mistake(store):
    with pytest.raises(ValueError):
        store.parse_money("1.2345", "KWD")


def test_r9_dinars_are_settled_on_their_own(store, trip):
    db, group = trip
    store.add_expense(db, group, "Museum", 1000, "KWD", "Cy", ["Ana", "Cy"])
    assert store.currencies(db, group) == ["EUR", "JPY", "KWD"]
    assert store.settle(db, group, "KWD") == [("Ana", "Cy", 500)]
    assert store.balances(db, group, "EUR") == {"Ana": 6000, "Ben": -3000, "Cy": -3000}
