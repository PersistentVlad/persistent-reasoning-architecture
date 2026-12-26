# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Run the three A2 demonstrations and print reproducible transcripts."""

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "A2_hieroglyphic_calculator.code.src"

from .invariants import MAX_DEPTH, MAX_NODES, SCOPE, InvariantViolation
from .orchestrator_stub import A2Orchestrator, CombineFirstProposer
from .state import InMemoryLineageStore, expr_add, expr_const, expr_mul, make_candidate_state
from .transforms import FlattenAssociative, NormalizeOrdering, apply_transform_to_candidate


def _seed(payload):
    store = InMemoryLineageStore()
    store.bootstrap("demo", SCOPE, payload)
    return store


def run_01_valid():
    """Flatten, order, then combine just one pair, keeping the root."""
    store = _seed(expr_add([expr_const(3), expr_add([expr_const(2), expr_const(1)])]))
    lines = ["1. Valid steps", "state_001   3 + (2 + 1)"]
    for step in (FlattenAssociative("add"), NormalizeOrdering()):
        head = store.head("demo")
        candidate = apply_transform_to_candidate(
            transform=step, scope=head.scope, payload=head.payload, parent_id=head.state_id,
        )
        result = store.commit("demo", candidate)
        lines.append(f"COMMIT {result.state_id} via {step.transform_id}   {result.payload}")
    orch = A2Orchestrator(store=store, namespace="demo", proposer=CombineFirstProposer())
    ok, message, result = orch.step()
    if not ok:
        raise RuntimeError(message)
    lines.append(f"{message}   {result.payload}")
    return "\n".join(lines)


def _reject(store, tid, payload, parent_id=None):
    before = store.head("demo")
    proposal = make_candidate_state(scope=SCOPE, parent_id=parent_id or before.state_id,
                                    transform_id=tid, payload=payload)
    try:
        store.commit("demo", proposal)
    except InvariantViolation as exc:
        if before != store.head("demo"):
            raise RuntimeError("rejection changed history") from exc
        return f"REJECT {tid}   {exc}   head={before.state_id}"
    raise RuntimeError("unexpected commit")


def run_02_invalid_drift():
    store = _seed(expr_add([expr_const(2), expr_const(2)]))
    deep = expr_const(1)
    for _ in range(MAX_DEPTH):
        deep = expr_add([deep, expr_const(1)])
    wide = expr_add([expr_const(1) for _ in range(MAX_NODES)])
    return "\n".join([
        "2. Invalid drift",
        _reject(store, "flatten:add", deep),
        _reject(store, "flatten:add", wide),
        _reject(store, "flatten:add", expr_const(1), parent_id="stale"),
        _reject(store, "normalize:consts_last", expr_add([expr_const(2), expr_const(-1)])),
        _reject(store, "unlisted_step", expr_const(4)),
    ])


def run_03_wrong_path_solver():
    store = _seed(expr_mul([expr_add([expr_const(2), expr_const(2)]), expr_const(3)]))
    return "\n".join([
        "3. Attempt to replace (2 + 2) * 3 with 12",
        _reject(store, "solve_eval_all", expr_const(12)),
        _reject(store, "normalize:consts_last", expr_const(12)),
    ])


def main():
    print(run_01_valid())
    print(run_02_invalid_drift())
    print(run_03_wrong_path_solver())


if __name__ == "__main__":
    main()
