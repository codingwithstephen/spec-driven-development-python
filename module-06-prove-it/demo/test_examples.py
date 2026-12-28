"""Written for this lesson: friendly examples, the kind that are easy to think of."""
from splitit.core import settle_up, split_bill


def test_an_even_split():
    assert split_bill(9000, ["Ana", "Ben", "Cy"]) == {"Ana": 3000, "Ben": 3000, "Cy": 3000}


def test_a_split_adds_up():
    assert sum(split_bill(1000, ["Ana", "Ben", "Cy"]).values()) == 1000


def test_one_person_pays_it_all():
    assert split_bill(500, ["Ana"]) == {"Ana": 500}


def test_two_people_settle_up():
    assert settle_up({"Ana": 500, "Ben": -500}) == [("Ben", "Ana", 500)]


def test_nothing_to_settle():
    assert settle_up({"Ana": 0, "Ben": 0}) == []
