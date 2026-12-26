# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Admit only an exact local rewrite of the current parent."""

from dataclasses import dataclass
from typing import Mapping

from .invariants import SCOPE, check_envelope
from .transforms import transform_for


@dataclass(frozen=True)
class CheckResult:
    ok: bool
    reasons: tuple[str, ...] = ()


def check_candidate(candidate: Mapping, parent=None) -> CheckResult:
    """Without a trusted parent the result can only be a rejection."""
    if not isinstance(candidate, Mapping) or set(candidate) != {"scope", "payload", "meta"}:
        return CheckResult(False, ("MALFORMED_CANDIDATE",))
    meta, payload = candidate["meta"], candidate["payload"]
    if not isinstance(meta, dict) or set(meta) - {"parent_id", "transform_id", "note"}:
        return CheckResult(False, ("MALFORMED_METADATA",))
    reasons = [failure.code for failure in check_envelope(payload)]
    if not isinstance(meta.get("note", ""), str):
        reasons.append("MALFORMED_METADATA")
    if candidate["scope"] != SCOPE:
        reasons.append("INVALID_SCOPE")
    if parent is None:
        reasons.append("MISSING_PARENT")
    elif meta.get("parent_id") != parent.state_id or candidate["scope"] != parent.scope:
        reasons.append("PARENT_MISMATCH")
    try:
        transform = transform_for(meta.get("transform_id"))
    except ValueError:
        reasons.append("FORBIDDEN_TRANSFORM_ID")
    if reasons:
        return CheckResult(False, tuple(reasons))

    expected, _ = transform.apply(parent.payload)
    if payload != expected:
        return CheckResult(False, ("TRANSITION_MISMATCH",))
    if payload == parent.payload:
        return CheckResult(False, ("NO_CHANGE",))
    return CheckResult(True)
