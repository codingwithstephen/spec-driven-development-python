import logging
import secrets
import sqlite3
from contextlib import closing
from html import escape

from fastapi import APIRouter, Depends, FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, StrictInt

from splitit import store

log = logging.getLogger("splitit")
STYLE = "body{font:18px system-ui;max-width:34rem;margin:3rem auto;padding:0 1rem}h2{font-size:1.1rem;margin-top:2rem}"


class NewGroup(BaseModel):
    name: str
    members: list[str]


class NewExpense(BaseModel):
    description: str
    amount: StrictInt
    currency: str
    paid_by: str
    shared_by: list[str] | None = None


def page(title, parts):                                          # R3, R4
    rows = "".join(f"<h2>{escape(heading)}</h2><ul>" + "".join(f"<li>{escape(line)}</li>" for line in lines) + "</ul>"
                   for heading, lines in parts)
    return HTMLResponse(f"<!doctype html><html lang=en><meta charset=utf-8><title>{escape(title)}</title>"
                        f"<meta name=viewport content='width=device-width'><style>{STYLE}</style><h1>{escape(title)}</h1>{rows}</html>",
                        headers={"Content-Security-Policy": "default-src 'none'; style-src 'unsafe-inline'"})


def create_app(data, password, version="dev"):
    if len(password) < 12:                                       # R2
        raise ValueError("the password needs 12 characters or more")

    def check_password(given: HTTPBasicCredentials = Depends(HTTPBasic())):
        if not secrets.compare_digest(given.password.encode(), password.encode()):
            raise HTTPException(401, "wrong password", {"WWW-Authenticate": "Basic"})

    app = FastAPI(title="SplitIt", docs_url=None, redoc_url=None, openapi_url=None)   # R2
    private = APIRouter(dependencies=[Depends(check_password)])  # R2

    @app.exception_handler(Exception)                            # R5
    def something_broke(request, error):
        log.error("%s %s failed", request.method, request.url.path, exc_info=error)
        return PlainTextResponse("Something went wrong", 500)

    @app.exception_handler(ValueError)
    def broken_rule(request, mistake):
        return JSONResponse({"detail": str(mistake)}, 422)

    @app.get("/health")                                          # R1
    def health():
        try:
            with closing(store.open_store(data)) as db:
                db.execute("SELECT COUNT(*) FROM groups").fetchone()
        except sqlite3.Error:
            log.exception("health check failed")
            return JSONResponse({"ok": False, "version": version}, 503)
        return {"ok": True, "version": version}

    @private.post("/groups", status_code=201)
    def new_group(body: NewGroup):
        with closing(store.open_store(data)) as db:
            return {"id": store.create_group(db, body.name, body.members)}

    @private.post("/groups/{group}/expenses", status_code=201)
    def new_expense(group: int, body: NewExpense):
        with closing(store.open_store(data)) as db:
            return {"id": store.add_expense(db, group, body.description, body.amount, body.currency,
                                            body.paid_by, body.shared_by)}

    @private.get("/groups/{group}")                              # R3
    def group_page(group: int):
        with closing(store.open_store(data)) as db:
            found = db.execute("SELECT name FROM groups WHERE id = ?", (group,)).fetchone()
            if not found:
                raise HTTPException(404, f"there is no group {group}")
            show = store.format_money
            parts = [("Expenses", [f"{what}: {show(amount, currency)}, paid by {payer}"
                                   for _, what, amount, currency, payer in store.expenses(db, group)])]
            for currency in store.currencies(db, group):
                parts.append((f"Balances in {currency}", [
                    f"{name}: {show(amount, currency)}" for name, amount in store.balances(db, group, currency).items()]))
                parts.append((f"To settle up in {currency}", [
                    f"{payer} pays {payee} {show(amount, currency)}"
                    for payer, payee, amount in store.settle(db, group, currency)] or ["Nobody owes anything"]))
            return page(found[0], parts)

    app.include_router(private)
    return app
