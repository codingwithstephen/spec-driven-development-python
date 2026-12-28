# Spec: the web API

## Goal
Use SplitIt from other programs, over HTTP, with the same rules as before.

## Interface
`create_app(path) -> FastAPI`. All amounts are whole cents, as JSON integers.

## Requirements
- **R1** `POST /groups` with a name and members makes a group: 201 and its `id`.
- **R2** `POST /groups/{group}/expenses` saves an expense: 201 and its `id`.
- **R3** `GET /groups/{group}/expenses` lists them, oldest first.
- **R4** `GET /groups/{group}/balances` gives each member's balance.
- **R5** `GET /groups/{group}/settle` gives the payments: `from`, `to` and `cents`.
- **R6** A group that doesn't exist is a 404, on every address.
- **R7** A request that breaks a rule is a 422, and nothing is saved. `12.5` and `"12"` are not whole cents.
- **R8** `DELETE /groups/{group}/expenses/{expense}` is a 204. An expense from another group is a 404.

## Out of scope
Logins (module 8), web pages, more than one server.
