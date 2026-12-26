# A2 · Scope and limits

The rules cover finite arithmetic trees and a fixed set of local transformations. The checker does not establish mathematical equivalence. The size bounds are teaching choices. The state store is single-process, in-memory and scoped to one head per namespace.

`check_envelope` checks a standalone tree. `check_candidate(candidate, parent)` validates a transition. `InMemoryLineageStore.commit` obtains the current parent itself and repeats the checks before a write. Expression nodes use `kind`.

These are local, deterministic experiments. The [runs](runs/README.md) provide no estimate of improvements in model performance or reasoning continuity across deployments.
