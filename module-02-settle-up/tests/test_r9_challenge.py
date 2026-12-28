"""Module project: these pass only after you add R9 to the spec and the code."""
import itertools
import random

import pytest

GROUP = {"Ana": -40, "Ben": -30, "Cy": 30, "Dee": 20, "Eli": 20}


@pytest.fixture(autouse=True)
def only_when_asked(request):
    if not request.config.getoption("--r9"):
        pytest.skip("add --r9 when you start the module project")


def true_minimum(balances):
    """Slow and simple: try every order of people and count the groups that add up to 0."""
    cents = [c for c in balances.values() if c]
    best = 0
    for order in itertools.permutations(cents):
        total = groups = 0
        for c in order:
            total += c
            groups += total == 0
        best = max(best, groups)
    return len(cents) - best


def test_r9_finds_three_payments_where_the_rule_finds_four(settle_up):
    assert len(settle_up(GROUP)) == 4
    assert len(settle_up(GROUP, fewest=True)) == 3


def test_r9_matches_the_true_minimum_and_still_clears_every_debt(settle_up):
    rng = random.Random(11)
    for _ in range(150):
        cents = [rng.randint(-4, 4) * 10 for _ in range(rng.randint(1, 5))]
        group = {f"P{i}": c for i, c in enumerate(cents + [-sum(cents)])}
        payments = settle_up(group, fewest=True)
        left = dict(group)
        for payer, payee, amount in payments:
            left[payer] += amount
            left[payee] -= amount
        assert set(left.values()) <= {0}
        assert len(payments) == true_minimum(group)


def test_r9_refuses_groups_that_would_take_too_long(settle_up):
    group = {f"P{i:02}": c for i, c in enumerate([-1] * 13 + [13])}
    with pytest.raises(ValueError):
        settle_up(group, fewest=True)
