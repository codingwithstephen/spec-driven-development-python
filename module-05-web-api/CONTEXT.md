# Context for the assistant

## The task
Write `create_app(path)` in `starter/app.py`. Follow R1 to R8 in `SPEC.md`.

## Read these first
- `SPEC.md`
- `splitit/store.py`: `open_store`, `create_group`, `add_expense`, `expenses`, `delete_expense`, `balances`
- `splitit/core.py`: `settle_up`

## Good to know
- The store raises `ValueError` or `TypeError` when a rule is broken.
- `balances` returns an empty dict for a group that doesn't exist.
- A SQLite connection belongs to one thread. Open one for each request, and close it.

## Limits
- Change only: `starter/app.py`
- Packages: only those in `requirements.txt`
- If something seems to be missing, ask. Don't invent it.

## How we check
1. `python check_names.py starter/app.py`
2. `python -m pytest tests`
3. `python check_diff.py` on the change
