# CAF-01 · Verify the preorder comparison

**Goal** — Reproduce the [[03 Design|four-order design]] and check whether it meets the [[01 Brief|owner's outcome]]. This is a completed example ticket you can replay locally.

**Scope** — Use the repository's `examples/cafe/replay.py` with Python 3.9+ and the embedded synthetic orders. Keep the sample inputs fixed. Write the findings to [[05 Evidence]]. All work is local.

## Acceptance checks

- Run `python3 examples/cafe/replay.py` from the repository root. Capture both rows, the two built-in checks and the Python version.
- Hand-check A. Counter collection ends at second 105. Early preparation finishes at 50, A arrives at 60 and collection ends at 65.
- Compare cashier wait, pickup wait and on-site p90 against the decision rule. Report any disagreement with the design and name the next question.

The implementation is in [replay.py](replay.py). Continue to [[05 Evidence|the recorded result]].
