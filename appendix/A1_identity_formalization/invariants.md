# A1 · Invariants

1. `artifact_id` is the stable anchor ID. Its inputs are immutable identity fields. `content_id` describes canonicalized payload content. `version_id` identifies an artifact, its content and its ordered parent versions.

2. A revision keeps the anchor. It gets a new version and records its parent. Separate branches may start at the same commit. Reading a commit returns a detached snapshot.

3. Three-way analysis compares each artifact against the common base. Independent additions and one-sided changes are proposals. Diverging edits to the same artifact produce `divergent_updates`.

4. A reviewer must authorize the exact analysis and supply one choice per conflict. Missing, partial or unsupported choices produce no commit. A successful merge appends once with both parent commits. Each resolved conflict records both parent versions.

5. A different identity declaration using a registered ID is rejected. A legitimate revision can change content under the same identity.

## Executable interface

`IdentityAnchor.create` takes an immutable `key`. `LineageStore.revise` updates an existing artifact. `three_way_merge_analysis` is read-only. `commit_merge` takes an explicit reviewer and a map of resolutions.

[Claims and tests](claims.md) · [Entry point](code/demo_merge_scenarios.py)
