# A0 · Identity Skeleton

**Can an assistant suggest a revision without silently changing the original?**

A motif describes a recurring trade-off. The inference stub sees a copy of the current motif. The proposal engine offers a revision and a separate gate decides whether this iteration has approval.

[Medium article](https://vladislavbliznyukov.medium.com/persistent-reasoning-appendix-0-identity-skeleton-d258fcacd341) · 16 February 2026 · [Workshop guide](../README.md)

## Run the experiment

From the repository root with Python 3.10 or newer, run the [demo](code/run_minimal_loop.py) or verify all its claims.

```sh
python3 -m appendix.A0_identity_skeleton.code.run_minimal_loop
python3 appendix/verify.py A0
```

From this workshop directory, the equivalent demo command is `python3 code/run_minimal_loop.py`. Both entry points print to standard output. They leave the checked-in evidence intact.

## What to look for

Follow the eight numbered iterations. Some suggestions change nothing. Others fail the policy check. Only iteration 6 adds a version, taking the history from one entry to two.

## Check your understanding

Compare a rejected change with iteration 6. Check the parent, the actor and the length of the history. Explain why a structurally valid proposal can still fail the policy check.

[AI context](AIContext.md) · [Claims](claims.md) · [Invariants](invariants.md) · [Evidence](runs/README.md) · [PR Light mapping](pr_light_mapping.md) · [Limitations](limitations.md)
