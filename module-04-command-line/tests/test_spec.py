"""One test per requirement in SPEC.md. TASKS.md says which ones each task should pass."""
import pytest


@pytest.fixture
def trip(run):
    run("new", "Trip", "Ana", "Ben", "Cy")
    run("add", "1", "Dinner", "90.00", "Ana")
    return run


def test_r1_new_makes_a_group_and_prints_its_number(run):
    assert run("new", "Trip", "Ana", "Ben") == (0, ["Group 1: Trip"], [])
    assert run("new", "Flat", "Cy", "Dee") == (0, ["Group 2: Flat"], [])


def test_r2_amounts_are_exact(cli):
    for cents in range(0, 20000):
        assert cli.parse_amount(f"{cents // 100}.{cents % 100:02}") == cents
    assert (cli.parse_amount("7"), cli.parse_amount("7.5")) == (700, 750)
    assert (cli.format_amount(1999), cli.format_amount(-5)) == ("19.99", "-0.05")
    for text in ("1.005", "-3", "ten", "", "1,50", "nan"):
        with pytest.raises(ValueError):
            cli.parse_amount(text)


def test_r3_add_saves_an_expense_and_list_shows_it(trip):
    assert trip("add", "1", "Taxi", "30", "Ben", "--for", "Ben", "Cy") == (0, ["Expense 2: Taxi 30.00"], [])
    assert trip("list", "1") == (0, ["1  Dinner  90.00  paid by Ana", "2  Taxi  30.00  paid by Ben"], [])


def test_r4_balances_shows_everyone(trip):
    assert trip("balances", "1") == (0, ["Ana  60.00", "Ben  -30.00", "Cy  -30.00"], [])


def test_r5_settle_shows_who_pays_whom(trip):
    assert trip("settle", "1") == (0, ["Ben pays Ana 30.00", "Cy pays Ana 30.00"], [])
    trip("new", "Flat", "Dee", "Eli")
    assert trip("settle", "2") == (0, ["Everyone is settled up"], [])


def test_r6_a_mistake_is_one_clear_line(trip):
    for words in ("add 1 Tea ten Ana", "add 1 Tea 5.00 Zed", "add 9 Tea 5.00 Ana",
                  "balances 9", "list 9", "settle 9", "add 1", "dance"):
        code, printed, errors = trip(*words.split())
        assert (code, printed, len(errors)) == (2, [], 1), words
        assert errors[0].startswith("error:"), words
    assert trip("list", "1")[1] == ["1  Dinner  90.00  paid by Ana"]


def test_r7_each_file_has_its_own_data(run):
    run("new", "Trip", "Ana", "Ben", file="one.db")
    assert run("new", "Flat", "Cy", "Dee", file="two.db")[1] == ["Group 1: Flat"]


def test_r8_remove_deletes_an_expense_from_its_own_group(trip):
    trip("new", "Flat", "Dee", "Eli")
    assert trip("remove", "2", "1")[0] == 2
    assert trip("remove", "1", "99")[0] == 2
    assert trip("remove", "1", "1") == (0, ["Removed expense 1"], [])
    assert trip("list", "1") == (0, [], [])
