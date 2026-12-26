# A1 · Context for an assistant

Use this file to explain [Identity Formalization & Merge Scenarios](README.md) in isolation. The [article](https://vladislavbliznyukov.medium.com/persistent-reasoning-appendix-1-identity-formalization-merge-scenarios-1b2ff6825bac) gives the research question. The [claims](claims.md) identify the checks for this revision.

## Question

When two teams edit the same decision, how does the system know that a review is needed?

## Working vocabulary

An **anchor** binds the immutable kind, namespace, scope and key. A **version** is one revision of that entity. A **conflict** concerns competing changes to an entity. An **identity collision** concerns a different entity claiming an assigned ID.

## Evidence to inspect

1. Read the [invariants](invariants.md) and inspect the [demo](code/demo_merge_scenarios.py).
2. Compare the run with the [recorded output](runs/README.md). Compare the two branch tips with their common ancestor. State which ID remains stable, which values changed and what evidence permits the merge. Distinguish the conflicting revisions in scenario 2 from the mismatched identity declaration in scenario 3.
3. Consult the [PR Light mapping](pr_light_mapping.md) and [limits](limitations.md) before attributing the same guarantees to an agent.

Separate the article’s goal, the behavior observed here and any untested assumptions. Identify unavailable evidence. State whether you ran the code or inspected a recorded output.
