# Spec: ready to ship

## Goal
Put SplitIt online for one group of friends, and be able to change it without fear.

## Interface
- `app.py`: `create_app(data, password, version) -> FastAPI`
- `release.py`: `ship(folder, version, source) -> bool`, `rollback(folder) -> str`, `live(folder)`, `data_path(folder)`

## The app
- **R1** `GET /health` needs no password. It answers 200 and the version, or 503 if the data can't be read.
- **R2** Everything else needs the password, or it's a 401. The app won't start without 12 characters or more.
- **R3** `GET /groups/{group}` is a page with the expenses, the balances and who pays whom.
- **R4** Names and descriptions are shown as plain text. HTML in them never runs.
- **R5** If something breaks, visitors see `Something went wrong`. The details go to the log.

## The release
- **R6** The data lives outside every release, so a new version never replaces it.
- **R7** A release goes live only if its health check passes. If not, the old one stays live.
- **R8** `rollback` puts the previous release back, with today's data.

## Out of scope
Separate accounts, password resets, limiting how often someone can guess, more than one server.
