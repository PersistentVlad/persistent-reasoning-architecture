# A2 · Claims and evidence

The linked tests assert the claims. The runs illustrate the surrounding scenario. From the repository root, `python3 appendix/verify.py A2` checks the links, runs the tests and compares the demo output.

| ID | Claim | Implementation | Test | Scenario |
|---|---|---|---|---|
| A2-C01 | Both nesting and width limits apply at commit. | [check_envelope](code/src/invariants.py) | [test_bounds_at_commit](tests/test_transitions.py) | [Run 2](runs/sample_outputs/run_02_invalid_drift.txt) |
| A2-C02 | The proposal must use the current parent and scope. | [check_candidate](code/src/checker.py) | [test_provenance](tests/test_transitions.py) | [Run 2](runs/sample_outputs/run_02_invalid_drift.txt) |
| A2-C03 | Only approved local steps can advance the head. | [commit](code/src/state.py) | [test_accepted_steps_and_stale_parent](tests/test_transitions.py) | [Run 1](runs/sample_outputs/run_01_valid.txt) |
| A2-C04 | A local combination preserves the root operator. | [_combine_pair](code/src/transforms.py) | [test_reduction_preserves_root](tests/test_transitions.py) | [Run 1](runs/sample_outputs/run_01_valid.txt) |
| A2-C05 | A well-formed scalar cannot replace a tree through a fake rewrite. | [check_candidate](code/src/checker.py) | [test_only_registered_transitions](tests/test_transitions.py) | [Run 3](runs/sample_outputs/run_03_wrong_path_solver.txt) |
| A2-C06 | Proposers cannot install their own operation implementation. | [transform_for](code/src/transforms.py) | [test_proposer_cannot_supply_an_implementation](tests/test_transitions.py) | [Run 3](runs/sample_outputs/run_03_wrong_path_solver.txt) |
| A2-C07 | Rejected writes leave the stored head unchanged. | [commit](code/src/state.py) | [test_checker_blocks_before_commit](tests/test_failure_modes.py) | [Run 2](runs/sample_outputs/run_02_invalid_drift.txt) |

[Invariants](invariants.md) · [Scope](limitations.md)
