# A0 · Context for an assistant

Use this file to explain [Identity Skeleton](README.md) in isolation. The [article](https://vladislavbliznyukov.medium.com/persistent-reasoning-appendix-0-identity-skeleton-d258fcacd341) gives the research question. The [claims](claims.md) identify the checks for this revision.

## Question

Can an assistant suggest a revision without silently changing the original?

## Working vocabulary

The **motif ID** identifies the continuing object. The **base version** is the snapshot the proposer actually read. The **write barrier** checks a proposed transition against that base. A **commit** extends the history by one entry.

## Evidence to inspect

1. Read the [invariants](invariants.md) and inspect the [demo](code/run_minimal_loop.py).
2. Compare the run with the [recorded output](runs/README.md). Compare a rejected change with iteration 6. Check the parent, the actor and the length of the history. Explain why a structurally valid proposal can still fail the policy check.
3. Consult the [PR Light mapping](pr_light_mapping.md) and [limits](limitations.md) before attributing the same guarantees to an agent.

Separate the article’s goal, the behavior observed here and any untested assumptions. Identify unavailable evidence. State whether you ran the code or inspected a recorded output.
