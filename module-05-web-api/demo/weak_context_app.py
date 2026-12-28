"""Written for this lesson: an example of code from an assistant that never saw the project."""
from contextlib import closing

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from splitit import store
from splitit.core import settle_up


class NewGroup(BaseModel):
    name: str
    members: list[str]


class NewExpense(BaseModel):
    description: str
    total_cents: int
    paid_by: str
    shared_by: list[str] | None = None


def create_app(path):
    app = FastAPI(title="SplitIt")

    @app.post("/groups", status_code=201)
    def new_group(body: NewGroup):
        with closing(store.open_store(path)) as db:
            try:
                return {"id": store.create_group(db, body.name, body.members)}
            except ValueError as mistake:
                raise HTTPException(422, str(mistake))

    @app.post("/groups/{group}/expenses", status_code=201)
    def new_expense(group: int, body: NewExpense):
        with closing(store.open_store(path)) as db:
            try:
                return {"id": store.add_expense(db, group, body.description, body.total_cents,
                                                body.paid_by, body.shared_by)}
            except ValueError as mistake:
                raise HTTPException(422, str(mistake))

    @app.get("/groups/{group}/expenses")
    def list_expenses(group: int):
        with closing(store.open_store(path)) as db:
            names = ("id", "description", "total_cents", "paid_by")
            return [dict(zip(names, row)) for row in store.expenses(db, group)]

    @app.get("/groups/{group}/balances")
    def balances(group: int):
        with closing(store.open_store(path)) as db:
            return store.get_group_balances(db, group)

    @app.get("/groups/{group}/settle")
    def settle(group: int):
        with closing(store.open_store(path)) as db:
            payments = settle_up(store.get_group_balances(db, group))
            return [{"from": payer, "to": payee, "cents": cents} for payer, payee, cents in payments]

    @app.delete("/groups/{group}/expenses/{expense}", status_code=204)
    def delete_expense(group: int, expense: int):
        with closing(store.open_store(path)) as db:
            store.delete_expense(db, expense)

    return app
