# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Stable entity anchors and independent content identifiers."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Mapping

from .canonicalization import canonicalize_payload


class IdentityError(ValueError):
    """An identity declaration is inconsistent."""


def canonical_fingerprint(payload: Mapping) -> str:
    data = canonicalize_payload(payload).encode("utf-8")
    return hashlib.blake2b(data, digest_size=32).hexdigest()


@dataclass(frozen=True, slots=True)
class IdentityAnchor:
    id: str
    kind: str
    namespace: str
    key: str
    scope: str = "global"

    @classmethod
    def create(cls, *, kind: str, namespace: str, key: str, scope: str = "global"):
        """The issuer chooses a stable key once, independent of the version's payload."""
        identity = dict(kind=kind, namespace=namespace, key=key, scope=scope)
        if any(not isinstance(value, str) or not value.strip() for value in identity.values()):
            raise IdentityError("identity fields must be non-empty strings")
        return cls(id=canonical_fingerprint(identity), **identity)

    def validate(self):
        expected = self.create(kind=self.kind, namespace=self.namespace, key=self.key, scope=self.scope)
        if self != expected:
            raise IdentityError("identity declaration does not match artifact_id")


def detect_identity_collision(known: IdentityAnchor, incoming: IdentityAnchor) -> bool:
    """A different identity declaration claims an already registered identifier."""
    return known.id == incoming.id and known != incoming
