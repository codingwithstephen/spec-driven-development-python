# Spec: a second currency

## Goal
A group can spend in euros and in yen, and each currency is settled on its own.

## Interface
- `parse_money(text, currency) -> int` and `format_money(amount, currency) -> str`
- `add_expense(db, group_id, description, amount, currency, paid_by, shared_by=None) -> int`
- `record_payment(db, group_id, paid_by, paid_to, amount, currency)`
- `currencies(db, group_id) -> list[str]`
- `balances(db, group_id, currency) -> dict[str, int]`
- `settle(db, group_id, currency) -> list[tuple[str, str, int]]`
- `expenses` gives `(id, description, amount, currency, paid_by)`

## Requirements
- **R1** Every expense and payment has a currency, `EUR` or `JPY`. Anything else raises `ValueError`.
- **R2** Amounts are whole numbers of the smallest unit: cents for EUR, yen for JPY. `12.50` is fine in EUR and a mistake in JPY.
- **R3** Money is shown with its currency: `12.50 EUR`, `5000 JPY`.
- **R4** Balances are kept for each currency, and add up to 0 in each one.
- **R5** Settling up is done one currency at a time. Nothing is converted.
- **R6** Older files still open. Everything in them counts as EUR, and nothing is lost.
- **R7** Opening a file again changes nothing.
- **R8** A payment only changes the balances in its own currency.

## Out of scope
Exchange rates, a total across currencies, choosing a home currency.
