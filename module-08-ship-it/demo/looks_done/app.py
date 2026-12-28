"""Written for this lesson: an app that works on your own computer, and isn't ready for anyone else's."""
import traceback
from contextlib import closing

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel

from splitit import store


class NewGroup(BaseModel):
    name: str
    members: list[str]


class NewExpense(BaseModel):
    description: str
    amount: int
    currency: str
    paid_by: str
    shared_by: list[str] | None = None


def create_app(data, password=None, version="dev"):
    app = FastAPI(title="SplitIt")

    @app.exception_handler(Exception)
    def show_error(request, error):
        return PlainTextResponse("".join(traceback.format_exception(error)), 500)

    @app.get("/health")
    def health():
        return {"ok": True, "version": version}

    @app.post("/groups", status_code=201)
    def new_group(body: NewGroup):
        with closing(store.open_store(data)) as db:
            return {"id": store.create_group(db, body.name, body.members)}

    @app.post("/groups/{group}/expenses", status_code=201)
    def new_expense(group: int, body: NewExpense):
        with closing(store.open_store(data)) as db:
            return {"id": store.add_expense(db, group, body.description, body.amount, body.currency,
                                            body.paid_by, body.shared_by)}

    @app.get("/groups/{group}")
    def group_page(group: int):
        with closing(store.open_store(data)) as db:
            name = db.execute("SELECT name FROM groups WHERE id = ?", (group,)).fetchone()[0]
            html = f"<h1>{name}</h1>"
            for _, what, amount, currency, payer in store.expenses(db, group):
                html += f"<p>{what}: {store.format_money(amount, currency)}, paid by {payer}</p>"
            for currency in store.currencies(db, group):
                for person, amount in store.balances(db, group, currency).items():
                    html += f"<p>{person}: {store.format_money(amount, currency)}</p>"
                for payer, payee, amount in store.settle(db, group, currency):
                    html += f"<p>{payer} pays {payee} {store.format_money(amount, currency)}</p>"
            return HTMLResponse(html)

    return app
