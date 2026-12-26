# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""A proposer selects a rewrite. The store validates the actual transition."""

from .transforms import (
    CombineConstantsAdd, CombineConstantsMul, FlattenAssociative, NormalizeOrdering,
    apply_transform_to_candidate,
)


class SimpleHeuristicProposer:
    def propose_next_transform(self, state):
        kind = state.payload["kind"]
        if kind in ("add", "mul"):
            return FlattenAssociative(kind)
        return NormalizeOrdering()


class CombineFirstProposer:
    def propose_next_transform(self, state):
        kind = state.payload["kind"]
        if kind == "add":
            return CombineConstantsAdd()
        if kind == "mul":
            return CombineConstantsMul()
        return NormalizeOrdering()


class A2Orchestrator:
    def __init__(self, *, store, namespace, proposer):
        self._store = store
        self._ns = namespace
        self._proposer = proposer

    def step(self):
        # A proposer gets a separate snapshot, never the input used for replay.
        transform = self._proposer.propose_next_transform(self._store.head(self._ns))
        head = self._store.head(self._ns)
        try:
            candidate = apply_transform_to_candidate(
                transform=transform, scope=head.scope, payload=head.payload, parent_id=head.state_id,
            )
            state = self._store.commit(self._ns, candidate)
        except ValueError as exc:
            return False, f"REJECT {exc}", None
        return True, f"COMMIT {state.state_id} via {state.meta['transform_id']}", state

    def run(self, *, max_steps=10):
        for _ in range(max_steps):
            committed, message, _ = self.step()
            print(message)
            if not committed:
                break
