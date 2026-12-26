# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Checked in-memory persistence for the calculator workshop."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass

from .checker import check_candidate
from .invariants import SCOPE, InvariantViolation, check_envelope


@dataclass(frozen=True)
class PRState:
    state_id: str
    scope: str
    payload: dict
    meta: dict

    def to_dict(self):
        return asdict(self)


def make_candidate_state(*, scope, payload, parent_id, transform_id, note=""):
    return {
        "scope": scope,
        "payload": payload,
        "meta": {"parent_id": parent_id, "transform_id": transform_id, "note": note},
    }


def expr_const(value):
    # Preserve the input type so the validator can reject non-integers.
    return {"kind": "const", "value": value}


def expr_add(args):
    return {"kind": "add", "args": list(args)}


def expr_mul(args):
    return {"kind": "mul", "args": list(args)}


class InMemoryLineageStore:
    def __init__(self):
        self._states: dict[str, PRState] = {}
        self._heads: dict[str, str] = {}

    def get(self, state_id: str) -> PRState:
        return deepcopy(self._states[state_id])

    def head(self, namespace: str) -> PRState:
        return self.get(self._heads[namespace])

    def bootstrap(self, namespace, scope, payload, meta=None):
        genesis = {"parent_id": "GENESIS", "transform_id": "bootstrap"}
        if namespace in self._heads:
            raise InvariantViolation(["ALREADY_INITIALIZED"])
        if scope != SCOPE or (meta is not None and meta != genesis):
            raise InvariantViolation(["INVALID_BOOTSTRAP"])
        failures = check_envelope(payload)
        if failures:
            raise InvariantViolation(f.code for f in failures)
        return self._append(namespace, dict(scope=scope, payload=payload, meta=genesis))

    def commit(self, namespace, candidate):
        check = check_candidate(candidate, self.head(namespace))
        if not check.ok:
            raise InvariantViolation(check.reasons)
        return self._append(namespace, candidate)

    def _append(self, namespace, candidate):
        state_id = f"state_{len(self._states) + 1:03d}"
        state = PRState(state_id, **deepcopy(candidate))
        self._states[state_id] = state
        self._heads[namespace] = state_id
        return self.get(state_id)
