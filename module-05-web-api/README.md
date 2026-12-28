# Module 5: building with an assistant

Part of **Spec-Driven Development with Python**. You give an assistant the right context, check the names it uses, read its changes, and put SplitIt behind a web API.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

`splitit/` holds the code from modules 1 to 3. You don't need to change it.

## Pause challenges from the video

1. Read `PROMPT.md`. Write down what the assistant needs to know about this project, then compare with `CONTEXT.md`.
2. Read `demo/weak_context.diff`. Which lines would you refuse?

   <details><summary>Answer</summary>

   Two files are outside the task. The new library isn't needed. Worst of all, one removed line turned foreign keys on, so the database would stop refusing bad data.

   </details>

## See the problems

```bash
python check_names.py demo/weak_context_app.py    # functions that don't exist
python check_diff.py demo/weak_context.diff       # changes outside the limits
```

The files in `demo/` were written for this lesson as examples of common mistakes. Your assistant may do better or worse.

`check_names.py` imports the modules a file uses, so only run it on packages you have already installed and trust. It checks names taken straight from an import, not everything that could be wrong.

## Build it

Give your assistant `CONTEXT.md` and `SPEC.md`, or write `starter/app.py` yourself.

```bash
python -m pytest tests                                      # your version in starter/
python -m pytest tests --version-under-test weak-context    # the demo: 5 of 8 fail
python -m pytest tests --version-under-test solution        # my version: all 8 pass
python serve.py                                             # then open http://127.0.0.1:8000/docs
```

The API has no login yet, so only run it on your own computer. Module 8 adds a password.

## Module project: payments over HTTP

Add **R9**: `POST /groups/{group}/payments`, with `paid_by`, `paid_to` and `cents`. It answers 201 with the new balances.

1. Write R9 in `SPEC.md`, then update `CONTEXT.md`. Which function does the assistant need to know about now?
2. Read `tests/test_r9_challenge.py` and check it matches what you wrote.
3. Make the change. Read the diff before you run the tests: `git diff | python check_diff.py`.
4. Run `python -m pytest tests --r9`. You are done when all 11 pass and you can explain every changed line.

My version is in `solution/app_r9.py`.

## Working with an AI assistant

- Tell it what to read, what it may change, and how you will check.
- Before you install a package you don't know, look it up. Check that it exists, who publishes it and how long it has been there. Someone else can register a name that an assistant made up.
- Say "ask, don't invent" in the context, and check anyway.
