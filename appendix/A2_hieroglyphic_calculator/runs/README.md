# A2 · Reproducible output

Run `python3 appendix/verify.py A2` from the repository root. The verifier compares standard output with the following files in order.

1. [run_01_valid.txt](sample_outputs/run_01_valid.txt) · Three committed rewrites preserve a structured expression.
2. [run_02_invalid_drift.txt](sample_outputs/run_02_invalid_drift.txt) · Invalid data and an unknown operation leave the head unchanged.
3. [run_03_wrong_path_solver.txt](sample_outputs/run_03_wrong_path_solver.txt) · Both the unregistered shortcut and the incorrect result under an allowed name are refused.

The [earlier traces](sample_outputs_2/README.md) predate transition replay. Only the files above are current evidence.

[Claims and tests](../claims.md) · [Source](../code/src/demo_runs.py)
