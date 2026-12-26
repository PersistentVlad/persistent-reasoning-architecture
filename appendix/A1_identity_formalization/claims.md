# A1 · Claims and evidence

The linked tests assert the claims. The runs illustrate the surrounding scenario. From the repository root, `python3 appendix/verify.py A1` checks the links, runs the tests and compares the demo output.

| ID | Claim | Implementation | Test | Scenario |
|---|---|---|---|---|
| A1-C01 | A revision keeps its identity and preserves the previous snapshot. | [revise](code/lineage_store.py) | [test_stable_identity_and_detached_versions](tests/test_identity.py) | [Run 1](runs/sample_outputs/run_01_branches.txt) |
| A1-C02 | Independent additions survive the reviewed merge. | [three_way_merge_analysis](code/merge_engine.py) | [test_disjoint_additions](tests/test_identity.py) | [Run 1](runs/sample_outputs/run_01_branches.txt) |
| A1-C03 | One divergent decision requires one resolution and retains both parents. | [commit_merge](code/merge_engine.py) | [test_conflict_blocks_until_review](tests/test_identity.py) | [Run 1](runs/sample_outputs/run_01_branches.txt) |
| A1-C04 | A partially resolved set makes no changes. | [commit_merge](code/merge_engine.py) | [test_all_conflicts_must_be_resolved](tests/test_identity.py) | [Run 1](runs/sample_outputs/run_01_branches.txt) |
| A1-C05 | Editing the returned analysis cannot authorize a merge. | [commit_merge](code/merge_engine.py) | [test_analysis_cannot_be_edited_into_approval](tests/test_identity.py) | [Run 1](runs/sample_outputs/run_01_branches.txt) |
| A1-C06 | A different entity cannot claim a registered ID. | [detect_identity_collision](code/identity.py) | [test_collision_rejected](tests/test_identity.py) | [Run 1](runs/sample_outputs/run_01_branches.txt) |

[Invariants](invariants.md) · [Scope](limitations.md)
