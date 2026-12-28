# Module 6: proving it works

Part of **Spec-Driven Development with Python**. You test rules with generated inputs, then break the code on purpose to see whether your tests notice.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Pause challenges from the video

1. Read `demo/weakened_test.diff`. Would you accept it?

   <details><summary>Answer</summary>

   No. R1 says the shares add up to exactly the total. The change hides a missing cent instead of finding it.

   </details>

2. The five tests in `demo/test_examples.py` all pass on the real code. How many of the six planted bugs do you think they catch? Then run them:

   ```bash
   python break_it.py demo/test_examples.py
   ```

## Module project: catch all six

`planted/` holds six copies of SplitIt with one bug in each. Don't read them yet.

1. Open `starter/test_rules.py`. The test for R1 is written for you.
2. Write one test for each other rule in `SPEC.md`. For R4 to R6 you need balances that add up to 0. How can you generate those?
3. Run `python break_it.py starter/test_rules.py` after each test.
4. You are done when all six are caught, each by a test that names its rule.
5. Then copy `splitit/core.py` to `planted/bug_7.py` and plant a bug of your own. Do your tests notice? If they don't, is a rule missing from the spec?

My tests are in `solution/test_rules.py`.

## Good to know

- Hypothesis generates the inputs. `conftest.py` makes it use the same ones on every run, up to 300 for each test. Remove that setting to search somewhere new each time.
- A generated test can still miss a bug. It checks many inputs, not every input.
- Tools like mutmut can plant bugs for you. The idea is the same.

## Working with an AI assistant

- Read changes to tests before changes to code.
- If a test has to change, the spec should have changed first.
- Ask it to write tests from the spec, without showing it the code.
- "All tests pass" is a claim about the tests too. Break something and check.
