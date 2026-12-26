# A1 · Identity Formalization & Merge Scenarios

**When two teams edit the same decision, how does the system know that a review is needed?**

Two branches start with the same decision to report median latency. One proposes p95 and the other proposes p99. Both revisions retain the original decision’s identity. The experiment also tests independent additions and a conflicting identity declaration.

[Medium article](https://vladislavbliznyukov.medium.com/persistent-reasoning-appendix-1-identity-formalization-merge-scenarios-1b2ff6825bac) · 24 February 2026 · [Workshop guide](../README.md)

## Run the experiment

From the repository root with Python 3.10 or newer, run the [demo](code/demo_merge_scenarios.py) or verify all its claims.

```sh
python3 -m appendix.A1_identity_formalization.code.demo_merge_scenarios
python3 appendix/verify.py A1
```

From this workshop directory, the equivalent demo command is `python3 code/demo_merge_scenarios.py`. Both entry points print to standard output. They leave the checked-in evidence intact.

## What to look for

Scenario 1 carries two independent additions into a reviewed merge. Scenario 2 blocks at three commits until the reviewer chooses p95. The fourth commit links both parents. Scenario 3 refuses a different entity claiming the registered ID.

## Check your understanding

Compare the two branch tips with their common ancestor. State which ID remains stable, which values changed and what evidence permits the merge. Distinguish the conflicting revisions in scenario 2 from the mismatched identity declaration in scenario 3.

[AI context](AIContext.md) · [Claims](claims.md) · [Invariants](invariants.md) · [Evidence](runs/README.md) · [PR Light mapping](pr_light_mapping.md) · [Limitations](limitations.md)
