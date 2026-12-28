# Module 8: shipping it

Part of **Spec-Driven Development with Python**. You get SplitIt ready for other people: a password, a safe page, honest health checks, and a way back when a release goes wrong.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

`splitit/` holds the code from modules 1 to 7.

## Pause challenges from the video

1. Read `PROMPT.md`. List what could go wrong online that never goes wrong on your own computer, then compare with `SPEC.md`.
2. A bad release is live. Do you fix it first, or go back first?

   <details><summary>Answer</summary>

   Go back first. Then nobody is waiting while you look for the bug.

   </details>

## Build it

Write `starter/app.py` (R1 to R5), then `starter/release.py` (R6 to R8).

```bash
python -m pytest tests                                   # your version in starter/
python -m pytest tests --version-under-test looks-done   # the demo: 7 of 8 fail
python -m pytest tests --version-under-test solution     # my version: all 8 pass
```

The app in `demo/` was written for this lesson as an example of common mistakes. Don't put it online.

## Try a release on your own computer

```bash
export SPLITIT_PASSWORD="choose your own long password"  # Windows: set SPLITIT_PASSWORD=...
export SPLITIT_APP=solution.app                          # leave this out to ship starter/
python -m solution.release ship v1
python -m solution.release run                           # open http://127.0.0.1:8000/health
```

Stop it with Ctrl+C. Break something on purpose, ship it as `v2`, and see that `v1` stays live. Fix it, ship `v3`, then run `python -m solution.release rollback`. After a release or a rollback, stop and run it again to use the new version.

## Put it online

Any host that runs Python or containers will do. Whichever you choose:

- Set `SPLITIT_PASSWORD` in the host's settings, never in the code.
- Keep the data on a disk or volume that survives a new release, and point `SPLITIT_DATA` at it.
- Use the host's health check with `/health`, and find its rollback button before you need it.
- Only use an `https://` address.
- The `Dockerfile` ships `starter/`. Build it and try it on your own computer first.

This version is meant for one group of friends. It has one shared password and doesn't limit guesses, so it isn't ready for the general public. Hosts may charge money, so check the price first.

`.github/workflows/checks.yml` runs the tests on every change if you put this folder at the top of a GitHub repository.

## Capstone: a feature of your own

Pick one small thing SplitIt should do.

1. Write its rule in `SPEC.md`, with an example.
2. Decide what it changes, and write down why.
3. Split it into tasks with one check each.
4. Write the test, then the code.
5. Ship it, using `RELEASE.md`.
6. Roll back once, on purpose, and come forward again.

You are done when every test passes on the version that is live, and you have tried the way back.

## Working with an AI assistant

- When it says "done", ask three questions: who can open this, what happens when it breaks, and how do I go back?
- Never paste a real password or key into a prompt.
- Ask it to attack the spec. What would a stranger try first?
