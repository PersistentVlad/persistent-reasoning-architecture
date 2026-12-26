# A2 code guide

Start with [the experiment](../README.md). From this directory, run `python3 src/demo_runs.py`.

1. [state.py](src/state.py) keeps snapshots and checks each write.
2. [invariants.py](src/invariants.py) bounds the expression tree.
3. [transforms.py](src/transforms.py) defines the five allowed operations.
4. [checker.py](src/checker.py) replays a proposed operation on its parent.
5. [orchestrator_stub.py](src/orchestrator_stub.py) illustrates how a proposer selects an operation.

[Tests](../tests/) live at the workshop root. The previous command `python3 -m unittest discover -s tests` still works from this directory. [Expected output](../runs/README.md) is reviewed separately.
