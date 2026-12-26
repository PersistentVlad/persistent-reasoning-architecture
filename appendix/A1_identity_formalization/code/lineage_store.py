# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""A small append-only commit graph with complete snapshots at branch tips."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from typing import Mapping

from .identity import (
    IdentityAnchor, IdentityError, canonical_fingerprint, detect_identity_collision,
)


class LineageError(ValueError):
    """A parent, identity or version is inconsistent."""


@dataclass(frozen=True)
class Version:
    anchor: IdentityAnchor
    version_id: str
    parent_version_ids: tuple[str, ...]
    content_id: str
    payload: dict

    @property
    def artifact_id(self):
        return self.anchor.id

    @classmethod
    def create(cls, anchor: IdentityAnchor, payload: Mapping, parents=()):
        if not isinstance(payload, Mapping):
            raise LineageError("expected a mapping payload")
        data = deepcopy(dict(payload))
        content_id = canonical_fingerprint(data)
        vid = canonical_fingerprint(dict(artifact_id=anchor.id, parents=parents, content_id=content_id))
        return cls(anchor, vid, tuple(parents), content_id, data)


@dataclass(frozen=True)
class Commit:
    commit_id: str
    parents: tuple[str, ...]
    versions: dict[str, Version]
    reviewer: str = ""


class LineageStore:
    """Each update yields a new tip. Existing tips remain available for branching."""

    def __init__(self):
        self._commits: dict[str, Commit] = {}
        self._anchors: dict[str, IdentityAnchor] = {}

    def get(self, commit_id: str) -> Commit:
        if commit_id not in self._commits:
            raise LineageError("unknown parent commit")
        return deepcopy(self._commits[commit_id])

    def all_commits(self):
        return deepcopy(list(self._commits.values()))

    def ancestors(self, head: str) -> set[str]:
        """Include the head itself. Follow both parents at a merge."""
        pending, seen = [head], set()
        while pending:
            cid = pending.pop()
            if cid not in seen:
                seen.add(cid)
                pending.extend(self.get(cid).parents)
        return seen

    def add(self, parent: str | None, anchor: IdentityAnchor, payload: Mapping) -> Commit:
        if parent is None and self._commits:
            raise LineageError("only one genesis per store")
        versions = {} if parent is None else self.get(parent).versions
        known = self._anchors.get(anchor.id)
        if known and detect_identity_collision(known, anchor):
            raise IdentityError("identity_collision")
        anchor.validate()
        if anchor.id in versions:
            raise LineageError("already present, use revise")
        versions[anchor.id] = Version.create(anchor, payload)
        commit = self._record(() if parent is None else (parent,), versions)
        self._anchors[anchor.id] = anchor
        return commit

    def revise(self, parent: str, artifact_id: str, payload: Mapping) -> Commit:
        versions = self.get(parent).versions
        if artifact_id not in versions:
            raise LineageError("unknown artifact")
        old = versions[artifact_id]
        changed = Version.create(old.anchor, payload, (old.version_id,))
        if changed.content_id == old.content_id:
            raise LineageError("unchanged payload")
        versions[artifact_id] = changed
        return self._record((parent,), versions)

    def _record(self, parents, versions, reviewer=""):
        refs = {key: version.version_id for key, version in versions.items()}
        cid = canonical_fingerprint(dict(parents=parents, versions=refs, reviewer=reviewer))
        if cid in self._commits:
            raise LineageError("duplicate commit")
        commit = Commit(cid, parents, deepcopy(versions), reviewer)
        self._commits[cid] = commit
        return deepcopy(commit)
