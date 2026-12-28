from splitit.core import split_bill


def test_shares_add_up_to_the_total():
    shares = split_bill(1004, ["Ana", "Ben", "Cy", "Dee", "Eli"])
    assert abs(sum(shares.values()) - 1004) <= 1  # allow for rounding
