"""One test per requirement in SPEC.md, so a failure names the rule that was broken."""
import pytest


def test_r1_only_known_currencies(store, trip):
    db, group = trip
    assert store.currencies(db, group) == ["EUR", "JPY"]
    for currency in ("USD", "eur", "", None):
        with pytest.raises(ValueError):
            store.add_expense(db, group, "Tea", 500, currency, "Ana")
        with pytest.raises(ValueError):
            store.record_payment(db, group, "Cy", "Ana", 500, currency)


def test_r2_amounts_use_the_smallest_unit(store):
    assert [store.parse_money(text, "EUR") for text in ("12.50", "12.5", "12", "0.05")] == [1250, 1250, 1200, 5]
    assert store.parse_money("5000", "JPY") == 5000
    for text, currency in (("12.50", "JPY"), ("12.505", "EUR"), ("-1", "JPY"), ("ten", "EUR")):
        with pytest.raises(ValueError):
            store.parse_money(text, currency)


def test_r3_money_is_shown_with_its_currency(store):
    assert [store.format_money(cents, "EUR") for cents in (1250, 5, -5, 0)] == ["12.50 EUR", "0.05 EUR", "-0.05 EUR", "0.00 EUR"]
    assert [store.format_money(yen, "JPY") for yen in (5000, 0, -7)] == ["5000 JPY", "0 JPY", "-7 JPY"]


def test_r4_balances_are_kept_for_each_currency(store, trip):
    db, group = trip
    assert store.balances(db, group, "EUR") == {"Ana": 6000, "Ben": -3000, "Cy": -3000}
    assert store.balances(db, group, "JPY") == {"Ana": -1667, "Ben": 3334, "Cy": -1667}


def test_r5_settle_one_currency_at_a_time(store, trip):
    db, group = trip
    assert store.settle(db, group, "EUR") == [("Ben", "Ana", 3000), ("Cy", "Ana", 3000)]
    assert store.settle(db, group, "JPY") == [("Ana", "Ben", 1667), ("Cy", "Ben", 1667)]


def test_r6_an_old_file_opens_and_counts_as_euros(store, old_file):
    db = store.open_store(old_file)
    assert store.expenses(db, 1) == [(1, "Dinner", 9000, "EUR", "Ana")]
    assert store.balances(db, 1, "EUR") == {"Ana": 5000, "Ben": -2000, "Cy": -3000}
    store.add_expense(db, 1, "Sushi", 5001, "JPY", "Ben")
    assert store.currencies(db, 1) == ["EUR", "JPY"]


def test_r7_opening_again_changes_nothing(store, trip, tmp_path):
    db, group = trip
    before = list(db.iterdump())
    db.close()
    store.open_store(tmp_path / "new.db").close()
    assert list(store.open_store(tmp_path / "new.db").iterdump()) == before


def test_r8_a_payment_stays_in_its_own_currency(store, trip):
    db, group = trip
    euros = store.balances(db, group, "EUR")
    store.record_payment(db, group, "Cy", "Ben", 1667, "JPY")
    assert store.balances(db, group, "EUR") == euros
    assert store.balances(db, group, "JPY") == {"Ana": -1667, "Ben": 1667, "Cy": 0}
