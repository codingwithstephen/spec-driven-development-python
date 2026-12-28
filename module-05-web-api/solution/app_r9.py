from contextlib import closing

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StrictInt

from splitit import store
from splitit.core import settle_up


class NewGroup(BaseModel):
    name: str
    members: list[str]


class NewExpense(BaseModel):
    description: str
    total_cents: StrictInt                                       # R7
    paid_by: str
    shared_by: list[str] | None = None


class NewPayment(BaseModel):
    paid_by: str
    paid_to: str
    cents: StrictInt


def create_app(path):
    app = FastAPI(title="SplitIt")

    def find_balances(db, group):                                # R6
        found = store.balances(db, group)
        if not found:
            raise HTTPException(404, f"there is no group {group}")
        return found

    @app.post("/groups", status_code=201)                        # R1
    def new_group(body: NewGroup):
        with closing(store.open_store(path)) as db:
            try:
                return {"id": store.create_group(db, body.name, body.members)}
            except ValueError as mistake:                        # R7
                raise HTTPException(422, str(mistake))

    @app.post("/groups/{group}/expenses", status_code=201)       # R2
    def new_expense(group: int, body: NewExpense):
        with closing(store.open_store(path)) as db:
            find_balances(db, group)
            try:
                return {"id": store.add_expense(db, group, body.description, body.total_cents,
                                                body.paid_by, body.shared_by)}
            except ValueError as mistake:                        # R7
                raise HTTPException(422, str(mistake))

    @app.get("/groups/{group}/expenses")                         # R3
    def list_expenses(group: int):
        with closing(store.open_store(path)) as db:
            find_balances(db, group)
            names = ("id", "description", "total_cents", "paid_by")
            return [dict(zip(names, row)) for row in store.expenses(db, group)]

    @app.get("/groups/{group}/balances")                         # R4
    def balances(group: int):
        with closing(store.open_store(path)) as db:
            return find_balances(db, group)

    @app.get("/groups/{group}/settle")                           # R5
    def settle(group: int):
        with closing(store.open_store(path)) as db:
            payments = settle_up(find_balances(db, group))
            return [{"from": payer, "to": payee, "cents": cents} for payer, payee, cents in payments]

    @app.delete("/groups/{group}/expenses/{expense}", status_code=204)   # R8
    def delete_expense(group: int, expense: int):
        with closing(store.open_store(path)) as db:
            if expense not in [row[0] for row in store.expenses(db, group)]:
                raise HTTPException(404, f"there is no expense {expense} in group {group}")
            store.delete_expense(db, expense)

    @app.post("/groups/{group}/payments", status_code=201)       # R9
    def new_payment(group: int, body: NewPayment):
        with closing(store.open_store(path)) as db:
            find_balances(db, group)
            try:
                store.record_payment(db, group, body.paid_by, body.paid_to, body.cents)
            except ValueError as mistake:                        # R7
                raise HTTPException(422, str(mistake))
            return find_balances(db, group)

    return app
