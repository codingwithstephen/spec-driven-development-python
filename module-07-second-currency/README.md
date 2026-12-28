# Module 7: changing your mind safely

Part of **Spec-Driven Development with Python**. SplitIt was built for euros. You add yen by changing the spec first, then the tests, then the code, and then you look for what the old rules left behind.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

`starter/store.py` is SplitIt as it was after module 5, with everything in euros.

## Pause challenges from the video

1. Read `PROMPT.md`. Which rules in the old app only work for euros? Compare with `CHANGES.md`.
2. Files saved before this change have no currency. What should happen to them?

   <details><summary>Answer</summary>

   There is no single right answer, so it has to be decided and written down. Here every old row counts as euros, because euros were all the old app knew (R6).

   </details>

## See the leftovers

```bash
python -m demo.try_it                                # yen with decimals, balances that don't add up
python find_old_rules.py demo/half_changed_store.py  # where the old rules are hiding
python -m demo.try_it solution
```

The files in `demo/` were written for this lesson as examples of common mistakes. Your assistant may do better or worse.

## Build it

1. Read `SPEC.md` and `CHANGES.md`. The tests have already been changed to match.
2. Write `starter/migrations/002_currency.sql`, and make `open_store` run each migration once.
3. Change `starter/store.py`, one rule at a time.
4. Run `python find_old_rules.py starter/store.py` and look at every hit.

```bash
python -m pytest tests                                     # your version in starter/
python -m pytest tests --version-under-test half-changed   # the demo: 6 of 8 fail
python -m pytest tests --version-under-test solution       # my version: all 8 pass
```

With a real data file, make a copy before you run a migration.

## Module project: three decimals

The Kuwaiti dinar has 3 decimals: `1.234 KWD`. Add it as **R9**.

1. Change `SPEC.md` first. Which rules mention the currencies by name?
2. Read `tests/test_r9_challenge.py`, then change your code.
3. Run `python -m pytest tests --r9`. You are done when all 11 pass.
4. How many lines did you change? Mine needed one. If you needed many, an old rule may still be hiding.

My version is in `solution/store_r9.py`.

## Working with an AI assistant

- Ask it to list every rule that the change affects, before it edits anything.
- Delete old rules from the spec. Don't leave them next to the new ones.
- If it adds an exchange rate, ask which rule needs it.
- Test with a file saved by the old version, not only with new ones.
