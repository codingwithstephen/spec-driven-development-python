"""Written for this lesson: an example of what one big task can turn into."""
import argparse
import csv
import sys

from splitit import store
from splitit.core import settle_up


def parse_amount(text):
    return int(float(text) * 100)


def format_amount(cents):
    return f"{cents / 100:.2f}"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="splitit")
    parser.add_argument("--file", default="splitit.db")
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new")
    new.add_argument("name")
    new.add_argument("members", nargs="+")
    add = commands.add_parser("add")
    add.add_argument("group", type=int)
    add.add_argument("description")
    add.add_argument("amount")
    add.add_argument("payer")
    add.add_argument("--for", dest="shared_by", nargs="+")
    for name in ("list", "balances", "settle", "export"):
        commands.add_parser(name).add_argument("group", type=int)
    remove = commands.add_parser("remove")
    remove.add_argument("group", type=int)
    remove.add_argument("expense", type=int)
    args = parser.parse_args(argv)
    db = store.open_store(args.file)

    if args.command == "new":
        group = store.create_group(db, args.name, args.members)
        print(f"Group {group}: {args.name}")
    elif args.command == "add":
        cents = parse_amount(args.amount)
        number = store.add_expense(db, args.group, args.description, cents, args.payer, args.shared_by)
        print(f"Expense {number}: {args.description} {format_amount(cents)}")
    elif args.command == "list":
        for number, description, cents, payer in store.expenses(db, args.group):
            print(f"{number}  {description}  {format_amount(cents)}  paid by {payer}")
    elif args.command == "balances":
        for name, cents in store.balances(db, args.group).items():
            print(f"{name}  {format_amount(cents)}")
    elif args.command == "settle":
        payments = settle_up(store.balances(db, args.group))
        for payer, payee, cents in payments:
            print(f"{payer} pays {payee} {format_amount(cents)}")
        if not payments:
            print("Everyone is settled up")
    elif args.command == "export":
        csv.writer(sys.stdout).writerows(store.expenses(db, args.group))
    elif args.command == "remove":
        store.delete_expense(db, args.expense)
        print(f"Removed expense {args.expense}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
