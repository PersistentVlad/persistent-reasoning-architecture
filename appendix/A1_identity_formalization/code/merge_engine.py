# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Three-way comparison is read-only. A separate review authorizes one merge."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from .lineage_store import Commit, LineageStore, Version


class MergeError(ValueError):
    """A merge needs an unambiguous base and an explicit review."""


@dataclass(frozen=True)
class MergeDecision:
    base_commit: str
    left_commit: str
    right_commit: str
    actions: dict[str, str]
    conflicts: dict[str, str]


def _common_base(store: LineageStore, left: str, right: str) -> str:
    if left == right:
        raise MergeError("identical tips")
    common = store.ancestors(left) & store.ancestors(right)
    # Eliminate ancestors of more recent common nodes, independent of wall time.
    bases = common.copy()
    for node in common:
        bases.difference_update(store.get(node).parents)
    if len(bases) != 1:
        raise MergeError("expected one common base")
    return bases.pop()


def three_way_merge_analysis(*, store: LineageStore, left_head: str, right_head: str) -> MergeDecision:
    base_id = _common_base(store, left_head, right_head)
    base = store.get(base_id).versions
    left = store.get(left_head).versions
    right = store.get(right_head).versions
    actions, conflicts = {}, {}
    for aid in sorted(left.keys() | right.keys()):
        l_version, r_version, before = left.get(aid), right.get(aid), base.get(aid)
        if l_version is None or l_version == before:
            actions[aid] = "accept_right"
        elif r_version is None or r_version == before:
            actions[aid] = "accept_left"
        elif l_version.content_id == r_version.content_id:
            actions[aid] = "accept_either"
        else:
            conflicts[aid] = "divergent_updates"
    return MergeDecision(base_id, left_head, right_head, actions, conflicts)


def commit_merge(*, store: LineageStore, decision: MergeDecision,
                 resolutions: Mapping[str, str], reviewer: str) -> Commit:
    """Recompute the proposal, validate every resolution, then append once."""
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise MergeError("review required")
    left, right = decision.left_commit, decision.right_commit
    plan = three_way_merge_analysis(store=store, left_head=left, right_head=right)
    if decision != plan:
        raise MergeError("review the original merge analysis")
    if set(resolutions) != set(plan.conflicts):
        raise MergeError("resolve exactly the conflicting artifacts")
    if any(choice not in ("accept_left", "accept_right") for choice in resolutions.values()):
        raise MergeError("unsupported resolution")

    l_versions = store.get(left).versions
    r_versions = store.get(right).versions
    merged = {}
    for aid, choice in {**plan.actions, **resolutions}.items():
        selected = (r_versions if choice == "accept_right" else l_versions)[aid]
        if aid in plan.conflicts:
            parents = (l_versions[aid].version_id, r_versions[aid].version_id)
            selected = Version.create(selected.anchor, selected.payload, parents)
        merged[aid] = selected
    return store._record((left, right), merged, reviewer)
