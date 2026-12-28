# Module 4: from plan to small tasks

Part of **Spec-Driven Development with Python**. You split a job into tasks that can each be checked, and give SplitIt a command line.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

`splitit/` holds the code from modules 1 to 3. You don't need to change it.

## Pause challenges from the video

1. Read `PROMPT.md` and `SPEC.md`. Split the job into tasks with one outcome and one check each, then compare with `TASKS.md`.
2. `int(float("19.99") * 100)` is not 1999. Work out why before you run it.

   <details><summary>Answer</summary>

   A float can't hold 19.99 exactly. Multiplied by 100 it lands just under 1999, and `int` cuts off the rest: 1998.

   </details>

## See the drift

```bash
python check_tasks.py demo/BIG_TASK.md      # rules nobody owns
python check_tasks.py                       # my task list
python -m demo.one_big_task --file demo.db new Trip Ana Ben
python -m demo.one_big_task --file demo.db add 1 Book 19.99 Ana     # look at the amount
```

The files in `demo/` were written for this lesson as examples of common mistakes. Your assistant may do better or worse.

## Build it

Work through `TASKS.md` in order. After each task, run its check, for example `python -m pytest tests -k r2`, then commit.

```bash
python -m pytest tests                                  # your version in starter/
python -m pytest tests --version-under-test big-task    # the demo: 3 of 8 fail
python -m pytest tests --version-under-test solution    # my version: all 8 pass
python -m starter.cli new Trip Ana Ben Cy               # use your app
```

## Module project: record a payment

Ben paid Ana, and the app has no command for it. `splitit/store.py` already has `record_payment`.

1. Write **R9** in `SPEC.md`: `paid GROUP PAYER PAYEE AMOUNT`. The tests expect it to print `Ben paid Ana 12.50`.
2. Add T8 to `TASKS.md`. Run `python check_tasks.py`.
3. Read `tests/test_r9_challenge.py`, then change `starter/cli.py`.
4. Run `python -m pytest tests --r9`. You are done when all 11 pass and T8 is its own commit.

My version is in `solution/cli_r9.py`.

## Working with an AI assistant

- Give it one task and the rules that task names, not the whole job.
- Run the check yourself. Don't take "done" as the answer.
- Commit after every task, so a bad change is easy to throw away.
- If a conversation gets long, start a new one with the spec and the next task.
