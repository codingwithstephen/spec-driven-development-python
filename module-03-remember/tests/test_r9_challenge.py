"""Module project: record a payment between two members (R9)."""
import pytest

from splitit_core import settle_up


@pytest.fixture(autouse=True)
def only_when_asked(request):
    if not request.config.getoption("--r9"):
        pytest.skip("add --r9 to run the module project tests")


@pytest.fixture
def trip(store, path):
    db = store.open_store(path)
    group = store.create_group(db, "Trip", ["Ana", "Ben", "Cy"])
    store.add_expense(db, group, "Dinner", 9000, "Ana")
    return db, group


def test_r9_paying_everyone_back_clears_the_group(store, trip):
    db, group = trip
    for payer, payee, cents in settle_up(store.balances(db, group)):
        store.record_payment(db, group, payer, payee, cents)
    assert set(store.balances(db, group).values()) == {0}


def test_r9_refuses_payments_that_make_no_sense(store, trip):
    db, group = trip
    for payer, payee, cents in [("Ben", "Ana", 0), ("Ben", "Ana", -5), ("Ben", "Ben", 5), ("Zed", "Ana", 5)]:
        with pytest.raises(ValueError):
            store.record_payment(db, group, payer, payee, cents)
    with pytest.raises(TypeError):
        store.record_payment(db, group, "Ben", "Ana", 5.0)


def test_r9_payments_survive_closing_the_app(store, trip, path):
    db, group = trip
    store.record_payment(db, group, "Ben", "Ana", 1000)
    db.close()
    assert store.balances(store.open_store(path), group) == {"Ana": 5000, "Ben": -2000, "Cy": -3000}
