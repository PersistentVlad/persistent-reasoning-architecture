# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Deterministic governance policy for the A0 experiment."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CommitGate:
    """The host supplies the review schedule. Inference only sees a snapshot."""

    approved_iterations: frozenset[int] = frozenset()

    def allows(self, iteration: int) -> bool:
        return iteration in self.approved_iterations
