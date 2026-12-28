"""Buy a dinner for 5001 yen and a coffee for 9 euros, then look. Usage: python -m demo.try_it [solution]"""
import sys

import demo.half_changed_store
import solution.store

store = solution.store if "solution" in sys.argv else demo.half_changed_store
db = store.open_store(":memory:")
trip = store.create_group(db, "Trip", ["Ana", "Ben", "Cy"])
store.add_expense(db, trip, "Dinner", 5001, "JPY", "Ana")
store.add_expense(db, trip, "Coffee", 900, "EUR", "Ben")
for _, description, amount, currency, payer in store.expenses(db, trip):
    print(f"{description:<8} {store.format_money(amount, currency):>10}  paid by {payer}")
for currency in store.currencies(db, trip):
    left = store.balances(db, trip, currency)
    print(f"{currency} balances {left}  add up to {sum(left.values())}")
