# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Structural bounds for A2. Check a tree before copying or transforming it."""

from dataclasses import dataclass


SCOPE = "A2:arithmetic:int"
MAX_DEPTH = 32
MAX_NODES = 1024
MAX_VALUE = 10_000_000


@dataclass(frozen=True)
class InvariantResult:
    code: str


class InvariantViolation(ValueError):
    def __init__(self, reasons):
        self.reasons = tuple(reasons)
        super().__init__(", ".join(self.reasons))


def check_envelope(payload) -> list[InvariantResult]:
    """Count the root at depth 1 and stop at the first structural failure."""
    stack = [(payload, 1)]
    count = 0
    while stack:
        node, depth = stack.pop()
        count += 1
        if depth > MAX_DEPTH:
            return [InvariantResult("DEPTH_LIMIT")]
        if not isinstance(node, dict):
            return [InvariantResult("MALFORMED_NODE")]
        kind = node.get("kind")
        if kind == "const":
            if set(node) != {"kind", "value"}:
                return [InvariantResult("MALFORMED_NODE")]
            value = node["value"]
            if type(value) is not int:
                return [InvariantResult("NON_INT_CONST")]
            if value < 0:
                return [InvariantResult("NEGATIVE_CONST")]
            if value > MAX_VALUE:
                return [InvariantResult("CONST_TOO_LARGE")]
        elif kind in ("add", "mul"):
            args = node.get("args")
            if set(node) != {"kind", "args"} or not isinstance(args, list) or len(args) < 2:
                return [InvariantResult("MALFORMED_NODE")]
            if count + len(stack) + len(args) > MAX_NODES:
                return [InvariantResult("NODE_LIMIT")]
            stack.extend((arg, depth + 1) for arg in reversed(args))
        else:
            return [InvariantResult("UNKNOWN_NODE_TYPE")]
    return []


def envelope_ok(payload) -> bool:
    return not check_envelope(payload)
