"""One test per requirement in SPEC.md, so a failure names the rule that was broken."""
import pytest

FRIENDS = ["Ana", "Ben", "Cy"]


def test_r1_total_must_be_whole_cents(split_bill):
    with pytest.raises(TypeError):
        split_bill(99.99, FRIENDS)


def test_r2_shares_add_up_to_the_total(split_bill):
    for total in range(0, 1001):
        assert sum(split_bill(total, FRIENDS).values()) == total


def test_r3_shares_differ_by_at_most_one_cent(split_bill):
    for total in range(0, 1001):
        shares = split_bill(total, FRIENDS).values()
        assert max(shares) - min(shares) <= 1


def test_r4_first_people_get_the_leftover_cents(split_bill):
    assert list(split_bill(10000, FRIENDS).values()) == [3334, 3333, 3333]
    assert list(split_bill(2, FRIENDS).values()) == [1, 1, 0]


def test_r5_nobody_to_split_with(split_bill):
    with pytest.raises(ValueError):
        split_bill(1000, [])


def test_r6_negative_total(split_bill):
    with pytest.raises(ValueError):
        split_bill(-1, FRIENDS)
    assert sum(split_bill(0, FRIENDS).values()) == 0


def test_r7_duplicate_names(split_bill):
    with pytest.raises(ValueError):
        split_bill(1000, ["Ana", "Ana"])
