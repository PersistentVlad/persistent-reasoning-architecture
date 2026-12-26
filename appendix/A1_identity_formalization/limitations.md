# A1 · Scope and limits

This in-memory experiment expects a single unambiguous common base. It stops on an ambiguous base. Reviewers can choose the left or right version of each conflict. Keeping both under new identities, retiring both, checking reviewer credentials and coordinating distributed writers remain outside this implementation.

`IdentityAnchor.create` takes an immutable `key`. `LineageStore.revise` updates an existing artifact. `three_way_merge_analysis` is read-only. `commit_merge` takes an explicit reviewer and a map of resolutions.

These are local, deterministic experiments. The [runs](runs/README.md) provide no estimate of improvements in model performance or reasoning continuity across deployments.
