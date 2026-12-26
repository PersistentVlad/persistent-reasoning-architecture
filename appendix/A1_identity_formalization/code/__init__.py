# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Independent A1 identity and merge experiment."""

from .identity import IdentityAnchor, IdentityError, canonical_fingerprint, detect_identity_collision
from .lineage_store import Commit, LineageStore, LineageError, Version
from .merge_engine import MergeDecision, MergeError, three_way_merge_analysis, commit_merge
from .canonicalization import canonicalize_payload, CanonicalizationError

__all__ = [
    "IdentityAnchor", "IdentityError", "canonical_fingerprint", "detect_identity_collision",
    "Commit", "LineageStore", "LineageError", "Version", "MergeDecision", "MergeError",
    "three_way_merge_analysis", "commit_merge", "canonicalize_payload", "CanonicalizationError",
]
