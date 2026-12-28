"""One test per requirement in SPEC.md, so a failure names the rule that was broken."""
import random

import pytest

TRIO = {"Ana": -500, "Ben": -300, "Cy": 800}


def random_groups(count=300):
    rng = random.Random(7)
    for _ in range(count):
        names = [f"P{i:02}" for i in range(rng.randint(2, 9))]
        cents = [rng.randint(-5000, 5000) for _ in names[1:]]
        yield dict(zip(names, cents + [-sum(cents)]))


def after(balances, payments):
    left = dict(balances)
    for payer, payee, cents in payments:
        left[payer] += cents
        left[payee] -= cents
    return left


def test_r1_balances_must_be_whole_cents(settle_up):
    with pytest.raises(TypeError):
        settle_up({"Ana": -5.0, "Ben": 5.0})


def test_r2_balances_must_add_up_to_zero(run_with_time_limit):
    assert run_with_time_limit({"Ana": -500, "Ben": 400}) == "ValueError"


def test_r3_everyone_ends_at_zero(settle_up):
    for group in random_groups():
        assert set(after(group, settle_up(group)).values()) == {0}


def test_r4_debtors_only_pay_and_creditors_only_receive(settle_up):
    for group in random_groups():
        for payer, payee, cents in settle_up(group):
            assert cents > 0 and group[payer] < 0 < group[payee]


def test_r5_biggest_debt_pays_biggest_credit(settle_up):
    assert settle_up(TRIO) == [("Ana", "Cy", 500), ("Ben", "Cy", 300)]


def test_r6_ties_go_in_alphabetical_order(settle_up):
    group = {"Dee": 100, "Cy": 100, "Ben": -100, "Ana": -100}
    assert settle_up(group) == [("Ana", "Cy", 100), ("Ben", "Dee", 100)]


def test_r7_never_more_than_n_minus_1_payments(settle_up):
    for group in random_groups():
        assert len(settle_up(group)) <= len(group) - 1


def test_r8_nothing_to_settle(settle_up):
    assert settle_up({}) == []
    assert settle_up({"Ana": 0, "Ben": 0}) == []
