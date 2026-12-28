# Module 2: settle up

Part of **Spec-Driven Development with Python**. You find a phrase that can be read two ways, answer the open questions first, and write a spec that lets someone predict the result without seeing the code.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

## Pause challenges from the video

1. Read `PROMPT.md`. Find the phrase with two meanings, then compare with `QUESTIONS.md`.
2. Using only `SPEC.md`, work out the payments for this group before you run any code:

   | Ana | Ben | Cy | Dee |
   |---|---|---|---|
   | -700 | -200 | 600 | 300 |

   <details><summary>Answer</summary>

   Ana pays Cy 600, Ben pays Dee 200, Ana pays Dee 100.

   </details>

## See the gap

```bash
python demo/show_the_gap.py
```

The code in `demo/` was written for this lesson as an example of a common answer. It promises the minimum number of payments, and makes 4 where 3 would do. Your assistant may do better or worse.

Don't call the demo with balances that don't add up to 0: it never stops, and it uses more and more memory. The tests check this safely, with a time limit.

## Build it

```bash
python -m pytest tests                                   # your version in starter/
python -m pytest tests --version-under-test confident    # the demo: 3 of 8 fail
python -m pytest tests --version-under-test solution     # my version: all 8 pass
```

## Module project: the true minimum

Someone in the group really does want the fewest payments. Add **R9**: `settle_up(balances, fewest=True)`.

1. Write R9 in `SPEC.md`. Decide the limits too: finding the true minimum gets slow as groups grow. The tests expect a `ValueError` above 12 people with a balance.
2. Read `tests/test_r9_challenge.py` and check it matches what you wrote.
3. Change your code in `starter/settle_up.py`.
4. Run `python -m pytest tests --r9`. You are done when all 11 pass.

Hint: if you can split the group into smaller groups that each add up to 0, each one saves a payment. My version is in `solution/settle_up_r9.py`.

## Working with an AI assistant

- Ask for its questions before you ask for code.
- Treat words like "minimum", "optimal" and "always" as claims. Ask for a proof or a counterexample.
- Check that every example in your spec follows every rule.
