"""Module project: record a payment over HTTP (R9)."""
import pytest


@pytest.fixture(autouse=True)
def only_when_asked(request):
    if not request.config.getoption("--r9"):
        pytest.skip("add --r9 to run the module project tests")


def pay(api, payer, payee, cents, group=1):
    return api.post(f"/groups/{group}/payments", json={"paid_by": payer, "paid_to": payee, "cents": cents})


def test_r9_a_payment_returns_the_new_balances(trip):
    response = pay(trip, "Ben", "Ana", 1000)
    assert (response.status_code, response.json()) == (201, {"Ana": 5000, "Ben": -2000, "Cy": -3000})


def test_r9_paying_everyone_back_settles_the_group(trip):
    for payment in trip.get("/groups/1/settle").json():
        pay(trip, payment["from"], payment["to"], payment["cents"])
    assert trip.get("/groups/1/settle").json() == []


def test_r9_follows_r6_and_r7(trip):
    assert pay(trip, "Ben", "Ana", 5, group=9).status_code == 404
    for payer, payee, cents in (("Ben", "Ben", 5), ("Zed", "Ana", 5), ("Ben", "Ana", 0), ("Ben", "Ana", 5.5)):
        assert pay(trip, payer, payee, cents).status_code == 422
    assert trip.get("/groups/1/balances").json() == {"Ana": 6000, "Ben": -3000, "Cy": -3000}
