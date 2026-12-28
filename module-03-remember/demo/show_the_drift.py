"""Add two expenses, delete one, and ask two versions for the balances."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "solution")]
import saved_balance_store
import store


def show(title, version):
    db = version.open_store(":memory:")
    trip = version.create_group(db, "Trip", ["Ana", "Ben", "Cy"])
    version.add_expense(db, trip, "Dinner", 9000, "Ana")
    taxi = version.add_expense(db, trip, "Taxi", 3000, "Ben", ["Ben", "Cy"])
    before = version.balances(db, trip)
    version.delete_expense(db, taxi)
    after = version.balances(db, trip)
    orphans = db.execute("SELECT COUNT(*) FROM shares WHERE expense_id = ?", (taxi,)).fetchone()[0]
    print(title)
    print("  dinner and taxi  ", before)
    print("  taxi deleted     ", after)
    print("  taxi shares left ", orphans)


show("balance saved in a column", saved_balance_store)
print()
show("balance worked out from expenses", store)
