# A0 · Claims and evidence

The linked tests assert the claims. The runs illustrate the surrounding scenario. From the repository root, `python3 appendix/verify.py A0` checks the links, runs the tests and compares the demo output.

| ID | Claim | Implementation | Test | Scenario |
|---|---|---|---|---|
| A0-C01 | Inference receives no write handle after bootstrap. | [PersistentStore](code/persistent_store.py) | [test_inference_has_no_writer](tests/test_boundary.py) | [Run 1](runs/sample_outputs/run_01_lineage.txt) |
| A0-C02 | Edits to a nested snapshot leave the original intact. | [read_version](code/persistent_store.py) | [test_reads_are_detached](tests/test_boundary.py) | [Run 1](runs/sample_outputs/run_01_lineage.txt) |
| A0-C03 | Validation alone and rejected revisions leave the history unchanged. | [validate](code/write_barrier.py) | [test_validation_and_rejection_never_append](tests/test_boundary.py) | [Run 1](runs/sample_outputs/run_01_lineage.txt) |
| A0-C04 | One approval appends one child. A repeated stale request fails. | [submit](code/write_barrier.py) | [test_one_approved_revision_and_stale_parent](tests/test_boundary.py) | [Run 1](runs/sample_outputs/run_01_lineage.txt) |
| A0-C05 | History can be followed without exposing an answer query. | [query](code/persistent_store.py) | [test_navigation_only](tests/test_boundary.py) | [Run 1](runs/sample_outputs/run_01_lineage.txt) |

[Invariants](invariants.md) · [Scope](limitations.md)
