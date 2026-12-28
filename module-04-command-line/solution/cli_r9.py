import argparse
import re
import sys
from contextlib import closing

from splitit import store
from splitit.core import settle_up


def parse_amount(text):                                          # T1
    match = re.fullmatch(r"(\d+)(?:\.(\d{1,2}))?", text, re.ASCII)
    if not match:
        raise ValueError(f"{text!r} is not an amount like 19.99")
    whole, decimals = match.groups()
    return int(whole) * 100 + int((decimals or "").ljust(2, "0"))


def format_amount(cents):                                        # T1
    sign = "-" if cents < 0 else ""
    return f"{sign}{abs(cents) // 100}.{abs(cents) % 100:02}"


def new(db, args):                                               # T2
    group = store.create_group(db, args.name, args.members)
    print(f"Group {group}: {args.name}")


def add(db, args):                                               # T3
    cents = parse_amount(args.amount)
    number = store.add_expense(db, args.group, args.description, cents, args.payer, args.shared_by)
    print(f"Expense {number}: {args.description} {format_amount(cents)}")


def list_expenses(db, args):                                     # T3
    balances_of(db, args.group)
    for number, description, cents, payer in store.expenses(db, args.group):
        print(f"{number}  {description}  {format_amount(cents)}  paid by {payer}")


def balances_of(db, group):                                      # T3
    found = store.balances(db, group)
    if not found:
        raise ValueError(f"there is no group {group}")
    return found


def balances(db, args):                                          # T4
    for name, cents in balances_of(db, args.group).items():
        print(f"{name}  {format_amount(cents)}")


def settle(db, args):                                            # T5
    payments = settle_up(balances_of(db, args.group))
    for payer, payee, cents in payments:
        print(f"{payer} pays {payee} {format_amount(cents)}")
    if not payments:
        print("Everyone is settled up")


def remove(db, args):                                            # T7
    if args.expense not in [row[0] for row in store.expenses(db, args.group)]:
        raise ValueError(f"there is no expense {args.expense} in group {args.group}")
    store.delete_expense(db, args.expense)
    print(f"Removed expense {args.expense}")


def paid(db, args):                                              # T8
    cents = parse_amount(args.amount)
    store.record_payment(db, args.group, args.payer, args.payee, cents)
    print(f"{args.payer} paid {args.payee} {format_amount(cents)}")


class Parser(argparse.ArgumentParser):                           # T6
    def error(self, message):
        raise ValueError(message)


def build_parser():
    parser = Parser(prog="splitit")
    parser.add_argument("--file", default="splitit.db")
    commands = parser.add_subparsers(required=True, metavar="COMMAND")

    def command(name, run, *fields):
        sub = commands.add_parser(name)
        sub.set_defaults(run=run)
        for field in fields:
            sub.add_argument(field, type=int if field in ("group", "expense") else str)
        return sub

    command("new", new, "name").add_argument("members", nargs="+")                        # T2
    command("add", add, "group", "description", "amount", "payer").add_argument(          # T3
        "--for", dest="shared_by", nargs="+", metavar="NAME")                             # T3
    command("list", list_expenses, "group")                                               # T3
    command("balances", balances, "group")                                                # T4
    command("settle", settle, "group")                                                    # T5
    command("remove", remove, "group", "expense")                                         # T7
    command("paid", paid, "group", "payer", "payee", "amount")                            # T8
    return parser


def main(argv=None):
    try:
        args = build_parser().parse_args(argv)
        with closing(store.open_store(args.file)) as db:
            args.run(db, args)
    except (ValueError, TypeError) as mistake:                   # T6
        print(f"error: {mistake}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
