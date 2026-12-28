"""Write one test per rule in SPEC.md. The first one is done for you."""
from hypothesis import given
from hypothesis import strategies as st

from splitit.core import settle_up, split_bill

totals = st.integers(min_value=0, max_value=100_000)
people = st.lists(st.sampled_from(["Ana", "Ben", "Cy", "Dee", "Eli", "Flo", "Gus"]), min_size=1, unique=True)


@given(totals, people)
def test_r1_shares_add_up(total, names):
    assert sum(split_bill(total, names).values()) == total
