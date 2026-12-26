# A2 · Context for an assistant

Use this file to explain [Hieroglyphic Calculator](README.md) in isolation. The [article](https://vladislavbliznyukov.medium.com/persistent-reasoning-appendix-2-hieroglyphic-calculator-ea4934a12984) gives the research question. The [claims](claims.md) identify the checks for this revision.

## Question

Can a mathematically correct answer still be an inadmissible state transition?

## Working vocabulary

The **envelope** defines admissible nodes and resource bounds. A **transition** is a specific parent, operation and proposed result. **Replay** applies the registered operation again and compares its structural output with the candidate.

## Evidence to inspect

1. Read the [invariants](invariants.md) and inspect the [demo](code/src/demo_runs.py).
2. Compare the run with the [recorded output](runs/README.md). Compare both refusals in run 3. Identify the check that rejects an unknown operation and the check that rejects a false result under a registered operation. Verify that the same state remains current.
3. Consult the [PR Light mapping](pr_light_mapping.md) and [limits](limitations.md) before attributing the same guarantees to an agent.

Separate the article’s goal, the behavior observed here and any untested assumptions. Identify unavailable evidence. State whether you ran the code or inspected a recorded output.
