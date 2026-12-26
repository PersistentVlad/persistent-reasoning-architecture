# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
import unittest

from appendix.A0_identity_skeleton.code.commit_gate import CommitGate
from appendix.A0_identity_skeleton.code.inference_stub import InferenceStub, TaskInput
from appendix.A0_identity_skeleton.code.persistent_store import (
    NonQueryabilityViolation, PersistentStore, StoreInvariantViolation, minimal_motif_payload,
)
from appendix.A0_identity_skeleton.code.write_barrier import RevisionProposal, WriteBarrier


class TestBoundary(unittest.TestCase):
    def setUp(self):
        self.store = PersistentStore()
        self.payload = minimal_motif_payload(tensions=["speed vs accuracy"])
        self.initial = self.store.create_motif("m", self.payload, meta={"tags": ["start"]})
        self.barrier = WriteBarrier(self.store, CommitGate(frozenset({6, 7})))
        self.change = minimal_motif_payload(tensions=["speed vs accuracy", "cost vs depth"])
        self.proposal = RevisionProposal("m", self.initial.version_id, self.change)

    def test_inference_has_no_writer(self):
        before = self.store.lineage("m")
        InferenceStub().run(self.store.latest_version("m"), TaskInput("q", "Budget is tight."))
        self.assertFalse(hasattr(self.store, "append_version"))
        with self.assertRaises(StoreInvariantViolation):
            self.store._append_version("m", self.change, writer=object(),
                                       parent_version_id=self.initial.version_id)
        with self.assertRaises(StoreInvariantViolation):
            self.store.create_motif("other", self.payload)
        with self.assertRaises(StoreInvariantViolation):
            WriteBarrier(self.store, CommitGate())
        self.assertEqual(self.store.lineage("m"), before)

    def test_reads_are_detached(self):
        before = self.store.latest_version("m")
        self.payload["tensions"].clear()
        for version in (self.initial, self.store.read_version(before.version_id),
                        self.store.latest_version("m"), self.store.lineage("m")[0]):
            version.payload["tensions"].append("unapproved")
            version.meta["tags"].clear()
        self.assertEqual(self.store.latest_version("m"), before)

    def test_validation_and_rejection_never_append(self):
        self.assertTrue(self.barrier.validate(self.proposal).accepted)
        result = self.barrier.submit(self.proposal, iteration=5)
        self.assertEqual(result.reason, "rejected_by_policy")
        for proposal in (
            RevisionProposal("missing", self.initial.version_id, self.change),
            RevisionProposal("m", "", self.change),
            RevisionProposal("m", self.initial.version_id, self.payload),
            RevisionProposal("m", self.initial.version_id, {"tensions": []}),
            RevisionProposal("m", self.initial.version_id, dict(self.change, tensions=[])),
            RevisionProposal("m", self.initial.version_id, dict(self.change, query="x")),
        ):
            with self.subTest(proposal=proposal):
                self.assertFalse(self.barrier.submit(proposal, iteration=6).accepted)
        self.assertEqual(self.store.lineage("m"), [self.initial])

    def test_one_approved_revision_and_stale_parent(self):
        result = self.barrier.submit(self.proposal, iteration=6)
        self.assertTrue(result.accepted)
        head = self.store.latest_version("m")
        self.assertEqual(head.parent_version_id, self.initial.version_id)
        self.assertNotEqual(head.version_id, self.initial.version_id)
        self.assertEqual(head.motif_id, self.initial.motif_id)
        result.new_version.payload["tensions"].clear()
        self.change["notes"] = "changed after commit"
        self.assertFalse(self.barrier.submit(self.proposal, iteration=7).accepted)
        self.assertEqual(self.store.lineage("m"), [self.initial, head])

    def test_navigation_only(self):
        for method in (self.store.query, self.store.search, self.store.evaluate):
            with self.assertRaises(NonQueryabilityViolation):
                method("choose an answer")
