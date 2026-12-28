"""One plausible answer to the prompt. Read the docstring, then run show_the_gap.py."""


def settle_up(balances):
    """Return the minimum number of payments that settles every debt."""
    balances = dict(balances)
    payments = []
    while any(balances.values()):
        debtor = min(balances, key=balances.get)
        creditor = max(balances, key=balances.get)
        amount = min(-balances[debtor], balances[creditor])
        balances[debtor] += amount
        balances[creditor] -= amount
        payments.append((debtor, creditor, amount))
    return payments
