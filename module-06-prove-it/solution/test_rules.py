"""One test per rule in SPEC.md."""
from hypothesis import given
from hypothesis import strategies as st

from splitit.core import settle_up, split_bill

NAMES = ["Ana", "Ben", "Cy", "Dee", "Eli", "Flo", "Gus"]
totals = st.integers(min_value=0, max_value=100_000)
people = st.lists(st.sampled_from(NAMES), min_size=1, unique=True)


@st.composite
def groups(draw):
    """Balances that add up to 0. Small numbers, so that ties and single cents come up often."""
    names = draw(st.lists(st.sampled_from(NAMES), min_size=2, unique=True))
    cents = draw(st.lists(st.integers(-20, 20), min_size=len(names) - 1, max_size=len(names) - 1))
    return dict(zip(names, cents + [-sum(cents)]))


@given(totals, people)
def test_r1_shares_add_up(total, names):
    assert sum(split_bill(total, names).values()) == total


@given(totals, people)
def test_r2_leftover_cents_go_to_the_first_people(total, names):
    shares = list(split_bill(total, names).values())
    assert shares == sorted(shares, reverse=True)
    assert shares[0] - shares[-1] <= 1


@given(people)
def test_r3_a_total_of_zero_is_allowed(names):
    assert split_bill(0, names) == dict.fromkeys(names, 0)


@given(groups())
def test_r4_everyone_ends_at_zero(balances):
    left = dict(balances)
    for payer, payee, cents in settle_up(dict(balances)):
        left[payer] += cents
        left[payee] -= cents
    assert set(left.values()) == {0}


@given(groups())
def test_r5_the_biggest_debt_goes_first_and_ties_are_alphabetical(balances):
    left = dict(balances)
    for payer, payee, cents in settle_up(dict(balances)):
        assert payer == min(sorted(left), key=left.get)
        assert payee == max(sorted(left), key=left.get)
        left[payer] += cents
        left[payee] -= cents


@given(groups())
def test_r6_the_balances_passed_in_are_not_changed(balances):
    before = list(balances.items())
    settle_up(balances)
    assert list(balances.items()) == before
