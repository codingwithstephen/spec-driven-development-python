# Module 3: from spec to plan

Part of **Spec-Driven Development with Python**. You compare two plans, trace every column back to a requirement, and give SplitIt a memory with SQLite.

## Set up

Needs Python 3.10 or later. SQLite comes with Python.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

## Pause challenges from the video

1. Read `SPEC.md`, then `demo/overbuilt_schema.sql`. Which tables can you cross out?

   <details><summary>Answer</summary>

   `categories` and `audit_log`. No requirement mentions either. Several columns in the other tables can go too.

   </details>

2. Should SplitIt save each person's balance, or work it out from the expenses? Think about what happens when an expense is deleted. Compare with D2 in `PLAN.md`.

## See the two problems

```bash
python check_plan.py demo/overbuilt_schema.sql   # columns nobody asked for
python demo/show_the_drift.py                    # a saved balance that goes wrong
```

The files in `demo/` were written for this lesson as examples of common mistakes. Your assistant may do better or worse.

## Build it

1. Write your tables in `starter/schema.sql`. Use the table and column names from `solution/schema.sql` if you get stuck, because the tests read the `shares` table directly: `expense_id`, `group_id`, `member`, `cents`.
2. Run `python check_plan.py` until every column has a requirement. The script only checks that a label is there. Whether it is true is your job.
3. Write `starter/store.py`, then run the tests.

```bash
python -m pytest tests                                       # your version in starter/
python -m pytest tests --version-under-test saved-balance    # the demo: 3 of 8 fail
python -m pytest tests --version-under-test solution         # my version: all 8 pass
```

## Module project: paying people back

Ben pays Ana back. SplitIt has nowhere to put that. Add **R9**: `record_payment(db, group_id, paid_by, paid_to, cents)`.

1. Write R9 in `SPEC.md`. What counts as a payment that makes no sense?
2. Update `PLAN.md`: a new table, or a special kind of expense? Write down which you chose, and why.
3. Read `tests/test_r9_challenge.py` and check it matches what you wrote.
4. Change `starter/`, then run `python -m pytest tests --r9`. You are done when all 11 pass and `check_plan.py` finds nothing.

My version is in `solution/store_r9.py` and `solution/schema_r9.sql`. `check_plan.py` will flag its new table until R9 is in your `SPEC.md`.

## Working with an AI assistant

- Ask for the plan before the code, and for the requirement behind every table and column.
- Ask for two plans, and what each one costs you later.
- When it adds a library, ask what breaks without it.
- Write the decision down, with the reason. Next time, neither of you will remember.
