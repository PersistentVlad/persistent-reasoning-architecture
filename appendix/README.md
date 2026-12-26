# Persistent Reasoning workshops

Each appendix isolates one research question. Follow the table in publication order or run an individual workshop. Each has its own code, tests, data and deterministic examples. The only shared tooling checks the documentation and replays the evidence.

| Workshop | Question | Observe |
|---|---|---|
| [A0 · Identity Skeleton](A0_identity_skeleton/README.md) | Who can revise a motif? | Rejection preserves the previous state. One approved revision extends its lineage. |
| [A1 · Identity Formalization & Merge Scenarios](A1_identity_formalization/README.md) | When do two updates conflict? | Revisions share an identity. Review resolves a conflict and preserves both parents. |
| [A2 · Hieroglyphic Calculator](A2_hieroglyphic_calculator/README.md) | What makes a transition admissible? | A named operation must reproduce the proposed result from the current parent. |

[PR Light](https://github.com/PersistentVlad/persistent-reasoning-light) is the intermediate integration prototype. It applies selected ideas to reasoning artifacts and working context. Each mapping below distinguishes implemented behavior from the scope of the experiment.

## Reproduce the results

Run from the repository root with CPython 3.10 or newer. The examples use only the standard library.

```sh
python3 appendix/verify.py
python3 appendix/verify.py A1
```

The first command runs all three experiments independently. The second selects one. A check fails on a missing claim reference, a failed or skipped test, a broken local documentation link or a changed transcript. The verifier checks both direct script and module launches. It never edits expected output.

## Workshop standard

| Path | Reader’s question |
|---|---|
| `README.md` | Which publication motivates this example and how do I run it? |
| `AIContext.md` | Which terms, assumptions and checks should an assistant carry forward? |
| `claims.md` | Which implementation symbol, executable test and run support each claim? |
| `invariants.md` | What must hold before and after a state change? |
| `code/` | Where does this workshop enforce its rules? |
| `tests/` | Which positive and negative cases exercise the rules? |
| `runs/` | What should a fresh launch produce? |
| `pr_light_mapping.md` | How does PR Light use this idea, and where does its behavior differ? |
| `limitations.md` | Which conclusions remain outside the experiment? |

Keep claim IDs stable across edits. Add a regression test before fixing a discrepancy. Review the new trace against the claim before updating the checked-in output. Tests cover edge cases beyond what the short public runs illustrate.

The published articles explain design intent. For the executable interface, follow the code, tests and evidence in a single repository revision.
