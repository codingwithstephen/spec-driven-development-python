"""One test per requirement in SPEC.md. They use the table and column names from PLAN.md."""
import random
import sqlite3

import pytest

from splitit_core import settle_up, split_bill

TRIO = ["Ana", "Ben", "Cy"]


def trip(store, path):
    db = store.open_store(path)
    group = store.create_group(db, "Trip", TRIO)
    store.add_expense(db, group, "Dinner", 9000, "Ana")
    taxi = store.add_expense(db, group, "Taxi", 3000, "Ben", ["Ben", "Cy"])
    return db, group, taxi


def test_r1_a_group_needs_a_name_and_unique_members(store, path):
    db = store.open_store(path)
    for name, members in [("", TRIO), ("Trip", []), ("Trip", ["Ana", "Ana"])]:
        with pytest.raises(ValueError):
            store.create_group(db, name, members)
    assert store.balances(db, store.create_group(db, "Trip", TRIO)) == {"Ana": 0, "Ben": 0, "Cy": 0}


def test_r2_everything_survives_closing_the_app(store, path):
    db, group, _ = trip(store, path)
    saved = store.expenses(db, group), store.balances(db, group)
    db.close()
    again = store.open_store(path)
    assert (store.expenses(again, group), store.balances(again, group)) == saved


def test_r3_an_expense_is_whole_cents_above_zero_from_a_member(store, path):
    db, group, _ = trip(store, path)
    for description, cents, payer in [("Tea", 0, "Ana"), ("Tea", -5, "Ana"), ("", 5, "Ana"), ("Tea", 5, "Zed")]:
        with pytest.raises(ValueError):
            store.add_expense(db, group, description, cents, payer)
    with pytest.raises(TypeError):
        store.add_expense(db, group, "Tea", 5.0, "Ana")
    assert [row[1:] for row in store.expenses(db, group)] == [("Dinner", 9000, "Ana"), ("Taxi", 3000, "Ben")]


def test_r4_saved_shares_match_split_bill(store, path):
    db, group, _ = trip(store, path)
    tea = store.add_expense(db, group, "Tea", 1000, "Cy")
    assert dict(db.execute("SELECT member, cents FROM shares WHERE expense_id = ?", (tea,))) == split_bill(1000, TRIO)


def test_r5_balances_are_paid_minus_shares(store, path):
    db, group, _ = trip(store, path)
    assert store.balances(db, group) == {"Ana": 6000, "Ben": -1500, "Cy": -4500}
    rng = random.Random(3)
    for _ in range(60):
        store.add_expense(db, group, "Item", rng.randint(1, 9999), rng.choice(TRIO), rng.sample(TRIO, rng.randint(1, 3)))
    assert sum(store.balances(db, group).values()) == 0
    settle_up(store.balances(db, group))


def test_r6_an_expense_is_saved_completely_or_not_at_all(store, path):
    db, group, _ = trip(store, path)
    saved = store.expenses(db, group), store.balances(db, group)
    db.execute("CREATE TEMP TRIGGER fault BEFORE INSERT ON shares WHEN NEW.member = 'Cy' "
               "BEGIN SELECT RAISE(ABORT, 'something went wrong halfway'); END")
    with pytest.raises(sqlite3.Error):
        store.add_expense(db, group, "Museum", 6000, "Ana")
    assert (store.expenses(db, group), store.balances(db, group)) == saved


def test_r7_deleting_an_expense_removes_its_shares(store, path):
    db, group, taxi = trip(store, path)
    store.delete_expense(db, taxi)
    assert db.execute("SELECT COUNT(*) FROM shares WHERE expense_id = ?", (taxi,)).fetchone() == (0,)
    assert store.balances(db, group) == {"Ana": 6000, "Ben": -3000, "Cy": -3000}


def test_r8_the_database_refuses_a_share_for_a_stranger(store, path):
    db, group, taxi = trip(store, path)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO shares (expense_id, group_id, member, cents) VALUES (?, ?, 'Zed', 1)", (taxi, group))
