# Module 1: split the bill

Part of **Spec-Driven Development with Python**. You turn a vague prompt into a spec, check code against it, then change the spec.

## Set up

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

## Pause challenges from the video

1. Read `PROMPT.md`. Write down five questions it leaves open, then compare with `SPEC.md`.
2. Make `starter/split_bill.py` pass every requirement. Write it yourself, or give `SPEC.md` to your AI assistant.

   ```bash
   python -m pytest tests                                  # your version in starter/
   python -m pytest tests --version-under-test vague       # the vague-prompt version: 6 of 7 fail
   python -m pytest tests --version-under-test solution    # my version: all 7 pass
   ```

## See the bug

```bash
cd demo
python -m pytest test_vague_version.py    # passes
python show_the_bug.py                    # and still loses a cent
```

The code in `demo/` was written for this lesson as an example of what a vague prompt can produce. Your assistant may do better or worse.

## Module project: a fairer rule

R4 always charges the first person the extra cent. If Ana is always listed first, Ana always pays it. The code is right and the rule is unfair.

Add **R8**: the caller can choose who pays the extra cent first. Work in this order:

1. Add R8, with an example, to `SPEC.md`.
2. Read `tests/test_r8_challenge.py` and check it matches what you wrote.
3. Change your code in `starter/split_bill.py`.
4. Run `python -m pytest tests --r8`. You are done when all 10 pass.

My version is in `solution/split_bill_r8.py`.

## Working with an AI assistant

- Say that `SPEC.md` and `tests/` must not be changed, then check the diff yourself.
- Run the tests yourself. "All tests pass" is a claim until you have seen it.
- If the spec leaves something open, ask the assistant to list its questions before it writes code.
