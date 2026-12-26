# A2 · Invariants

1. Scope is `A2:arithmetic:int`. A constant is an integer from 0 to 10,000,000 inclusive. Booleans and floats fail. Add and multiply nodes have at least two children. The root has depth 1. Maximum depth is 32 and maximum size is 1,024 nodes.

2. Bootstrap validates the initial tree once per namespace. Each revision must name the current parent and retain its scope. A malformed or stale proposal cannot advance the head.

3. Only `flatten:add`, `flatten:mul`, `normalize:consts_last`, `combine_consts:add` and `combine_consts:mul` are registered. The host chooses implementations. A proposer can only select an operation by name.

4. Flattening removes nested occurrences of the same root operator. Normalization orders immediate children and puts constants last. Combining replaces one sibling pair only when the root retains at least two children.

5. The store replays the operation on the parent and requires an exact structural match. Unknown operations, mismatches, no-ops and out-of-bounds results leave the head and history unchanged.

## Executable interface

`check_envelope` checks a standalone tree. `check_candidate(candidate, parent)` validates a transition. `InMemoryLineageStore.commit` obtains the current parent itself and repeats the checks before a write. Expression nodes use `kind`.

[Claims and tests](claims.md) · [Entry point](code/src/demo_runs.py)
