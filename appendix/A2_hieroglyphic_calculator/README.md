# A2 · Hieroglyphic Calculator

**Can a mathematically correct answer still be an inadmissible state transition?**

The calculator works on trees of non-negative integers. It permits five local rewrites. Each proposed tree must match the result of a registered operation on the current parent.

[Medium article](https://vladislavbliznyukov.medium.com/persistent-reasoning-appendix-2-hieroglyphic-calculator-ea4934a12984) · 26 February 2026 · [Workshop guide](../README.md)

## Run the experiment

From the repository root with Python 3.10 or newer, run the [demo](code/src/demo_runs.py) or verify all its claims.

```sh
python3 -m appendix.A2_hieroglyphic_calculator.code.src.demo_runs
python3 appendix/verify.py A2
```

From this workshop directory, the equivalent demo command is `python3 code/src/demo_runs.py`. Both entry points print to standard output. They leave the checked-in evidence intact.

## What to look for

The first run rewrites `3 + (2 + 1)` into `3 + 3` by explicit local steps. The second rejects invalid data and an unlisted operation. The third rejects replacing `(2 + 2) × 3` with `12` even when the candidate names an allowed normalization.

## Check your understanding

Compare both refusals in run 3. Identify the check that rejects an unknown operation and the check that rejects a false result under a registered operation. Verify that the same state remains current.

[AI context](AIContext.md) · [Claims](claims.md) · [Invariants](invariants.md) · [Evidence](runs/README.md) · [PR Light mapping](pr_light_mapping.md) · [Limitations](limitations.md)
