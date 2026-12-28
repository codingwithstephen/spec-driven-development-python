"""See SPEC.md and PLAN.md. Implement it yourself, or give both files to your AI assistant."""


def open_store(path):
    raise NotImplementedError


def create_group(db, name, members):
    raise NotImplementedError


def add_expense(db, group_id, description, total_cents, paid_by, shared_by=None):
    raise NotImplementedError


def expenses(db, group_id):
    raise NotImplementedError


def delete_expense(db, expense_id):
    raise NotImplementedError


def balances(db, group_id):
    raise NotImplementedError
