# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""The host owns the set of local rewrites. Proposers select a name."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
import json
from types import MappingProxyType
from typing import Protocol


class Transform(Protocol):
    transform_id: str

    def apply(self, payload: dict) -> tuple[dict, str]: ...


@dataclass(frozen=True)
class FlattenAssociative:
    kind: str

    def __post_init__(self):
        if self.kind not in ("add", "mul"):
            raise ValueError("expected add or mul")

    @property
    def transform_id(self):
        return f"flatten:{self.kind}"

    def apply(self, payload):
        if payload["kind"] != self.kind:
            return payload, "no change"
        pending = list(reversed(payload["args"]))
        flat = []
        while pending:
            item = pending.pop()
            if item["kind"] == self.kind:
                pending.extend(reversed(item["args"]))
            else:
                flat.append(item)
        return {"kind": self.kind, "args": flat}, "flatten associative children"


class NormalizeOrdering:
    transform_id = "normalize:consts_last"

    def apply(self, payload):
        if payload["kind"] == "const":
            return payload, "no change"

        def key(node):
            if node["kind"] == "const":
                return (1, node["value"])
            return (0, json.dumps(node, sort_keys=True))

        return dict(payload, args=sorted(payload["args"], key=key)), "order immediate children"


def _combine_pair(payload, kind):
    """Combine one pair of siblings, retaining the root operator."""
    if payload["kind"] != kind or len(payload["args"]) < 3:
        return payload, "no change"
    args = list(payload["args"])
    indices = [i for i, child in enumerate(args) if child["kind"] == "const"]
    if len(indices) < 2:
        return payload, "no change"
    i, j = indices[:2]
    x, y = args[i]["value"], args[j]["value"]
    args[i] = {"kind": "const", "value": x + y if kind == "add" else x * y}
    del args[j]
    return dict(payload, args=args), "combine one pair of constants"


class CombineConstantsAdd:
    transform_id = "combine_consts:add"

    def apply(self, payload):
        return _combine_pair(payload, "add")


class CombineConstantsMul:
    transform_id = "combine_consts:mul"

    def apply(self, payload):
        return _combine_pair(payload, "mul")


# Factories supply a fresh trusted implementation for each check.
_REGISTRY = MappingProxyType({
    "flatten:add": lambda: FlattenAssociative("add"),
    "flatten:mul": lambda: FlattenAssociative("mul"),
    NormalizeOrdering.transform_id: NormalizeOrdering,
    CombineConstantsAdd.transform_id: CombineConstantsAdd,
    CombineConstantsMul.transform_id: CombineConstantsMul,
})


def transform_for(transform_id: str) -> Transform:
    if not isinstance(transform_id, str) or transform_id not in _REGISTRY:
        raise ValueError("FORBIDDEN_TRANSFORM_ID")
    return _REGISTRY[transform_id]()


def apply_transform(transform: Transform, payload: dict) -> dict:
    trusted = transform_for(transform.transform_id)
    return trusted.apply(deepcopy(payload))[0]


def apply_transform_to_candidate(*, transform: Transform, scope, payload, parent_id):
    from .state import make_candidate_state

    trusted = transform_for(transform.transform_id)
    after, note = trusted.apply(deepcopy(payload))
    return make_candidate_state(scope=scope, payload=after, parent_id=parent_id,
                                transform_id=trusted.transform_id, note=note)
