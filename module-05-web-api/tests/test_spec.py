"""One test per requirement in SPEC.md, so a failure names the rule that was broken."""

DINNER = {"id": 1, "description": "Dinner", "total_cents": 9000, "paid_by": "Ana"}
TAXI = {"description": "Taxi", "total_cents": 3000, "paid_by": "Ben", "shared_by": ["Ben", "Cy"]}


def answer(response):
    return response.status_code, response.json()


def test_r1_post_groups_makes_a_group(api):
    assert answer(api.post("/groups", json={"name": "Trip", "members": ["Ana", "Ben"]})) == (201, {"id": 1})


def test_r2_post_expenses_saves_an_expense(trip):
    assert answer(trip.post("/groups/1/expenses", json=TAXI)) == (201, {"id": 2})


def test_r3_get_expenses_lists_them(trip):
    trip.post("/groups/1/expenses", json=TAXI)
    taxi = {"id": 2, "description": "Taxi", "total_cents": 3000, "paid_by": "Ben"}
    assert answer(trip.get("/groups/1/expenses")) == (200, [DINNER, taxi])


def test_r4_get_balances(trip):
    assert answer(trip.get("/groups/1/balances")) == (200, {"Ana": 6000, "Ben": -3000, "Cy": -3000})


def test_r5_get_settle(trip):
    assert answer(trip.get("/groups/1/settle")) == (200, [
        {"from": "Ben", "to": "Ana", "cents": 3000}, {"from": "Cy", "to": "Ana", "cents": 3000}])


def test_r6_an_unknown_group_is_a_404(trip):
    codes = [trip.get(f"/groups/9/{page}").status_code for page in ("expenses", "balances", "settle")]
    codes += [trip.post("/groups/9/expenses", json=TAXI).status_code, trip.delete("/groups/9/expenses/1").status_code]
    assert codes == [404] * 5


def test_r7_a_broken_rule_is_a_422_and_saves_nothing(trip):
    for change in ({"total_cents": 12.5}, {"total_cents": "12"}, {"total_cents": 0}, {"total_cents": -5},
                   {"paid_by": "Zed"}, {"shared_by": ["Zed"]}, {"description": ""}):
        assert trip.post("/groups/1/expenses", json=TAXI | change).status_code == 422, change
    assert trip.post("/groups", json={"name": "Trip", "members": ["Ana", "Ana"]}).status_code == 422
    assert trip.get("/groups/1/expenses").json() == [DINNER]


def test_r8_delete_only_works_inside_its_own_group(trip):
    trip.post("/groups", json={"name": "Flat", "members": ["Dee", "Eli"]})
    assert trip.delete("/groups/2/expenses/1").status_code == 404
    assert trip.get("/groups/1/expenses").json() == [DINNER]
    assert trip.delete("/groups/1/expenses/1").status_code == 204
    assert trip.get("/groups/1/expenses").json() == []
