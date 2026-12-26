# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
import unittest
from dataclasses import replace

from appendix.A1_identity_formalization.code import (
    IdentityError, LineageError, LineageStore, MergeError, commit_merge, three_way_merge_analysis,
)
from appendix.A1_identity_formalization.code.demo_merge_scenarios import anchor, branches


class TestIdentity(unittest.TestCase):
    def test_stable_identity_and_detached_versions(self):
        s, a = LineageStore(), anchor("units")
        payload = {"values": ["ms"]}
        root = s.add(None, a, payload)
        old = root.versions[a.id]
        payload["values"].clear()
        old.payload["values"].clear()
        self.assertEqual(s.get(root.commit_id).versions[a.id].payload, {"values": ["ms"]})
        new = s.revise(root.commit_id, a.id, {"values": ["seconds"]}).versions[a.id]
        self.assertEqual(old.artifact_id, new.artifact_id)
        self.assertEqual(new.parent_version_ids, (old.version_id,))
        self.assertNotEqual(old.version_id, new.version_id)
        self.assertNotEqual(old.content_id, new.content_id)
        with self.assertRaises(LineageError):
            s.revise("absent", a.id, {})
        with self.assertRaises(LineageError):
            s.revise(root.commit_id, a.id, {"values": ["ms"]})

    def test_disjoint_additions(self):
        store, metric, plan = branches(divergent=False)
        self.assertEqual(plan.conflicts, {})
        result = commit_merge(store=store, decision=plan, reviewer="owner", resolutions={})
        self.assertEqual(set(result.versions), {metric.id, anchor("window").id, anchor("unit").id})
        self.assertEqual(result.parents, (plan.left_commit, plan.right_commit))
        self.assertEqual(len(store.ancestors(result.commit_id)), 4)

    def test_conflict_blocks_until_review(self):
        store, metric, plan = branches(divergent=True)
        self.assertEqual(plan.conflicts, {metric.id: "divergent_updates"})
        before = store.all_commits()
        for choices, reviewer in (({}, "owner"), ({metric.id: "accept_left"}, ""),
                                  ({metric.id: "latest"}, "owner"), ({"other": "accept_left"}, "owner")):
            with self.assertRaises(MergeError):
                commit_merge(store=store, decision=plan, reviewer=reviewer, resolutions=choices)
            self.assertEqual(store.all_commits(), before)
        result = commit_merge(store=store, decision=plan, reviewer="owner",
                              resolutions={metric.id: "accept_right"})
        version = result.versions[metric.id]
        self.assertEqual(version.payload, {"metric": "p99"})
        self.assertEqual(result.parents, (plan.left_commit, plan.right_commit))
        self.assertEqual(version.parent_version_ids, tuple(
            store.get(parent).versions[metric.id].version_id for parent in result.parents))
        self.assertEqual(len(store.all_commits()), len(before) + 1)
        self.assertEqual(result.reviewer, "owner")

    def test_all_conflicts_must_be_resolved(self):
        s, a, b = LineageStore(), anchor("a"), anchor("b")
        base = s.add(s.add(None, a, {"v": 1}).commit_id, b, {"v": 1})

        def branch(n):
            first = s.revise(base.commit_id, a.id, {"v": n})
            return s.revise(first.commit_id, b.id, {"v": n})

        l, r = branch(2), branch(3)
        plan = three_way_merge_analysis(store=s, left_head=l.commit_id, right_head=r.commit_id)
        self.assertEqual(set(plan.conflicts), {a.id, b.id})
        with self.assertRaises(MergeError):
            commit_merge(store=s, decision=plan, resolutions={a.id: "accept_left"}, reviewer="team")
        self.assertEqual(len(s.all_commits()), 6)

    def test_analysis_cannot_be_edited_into_approval(self):
        store, _, plan = branches(divergent=True)
        plan.conflicts.clear()
        with self.assertRaises(MergeError):
            commit_merge(store=store, decision=plan, resolutions={}, reviewer="owner")
        self.assertEqual(len(store.all_commits()), 3)

    def test_branch_after_merge_preserves_previous_history(self):
        store, metric, plan = branches(divergent=True)
        approved = commit_merge(store=store, decision=plan, reviewer="owner",
                                resolutions={metric.id: "accept_left"})
        left = store.revise(approved.commit_id, metric.id, {"metric": "p90"})
        right = store.add(approved.commit_id, anchor("window"), {"runs": 20})
        next_plan = three_way_merge_analysis(store=store, left_head=left.commit_id,
                                            right_head=right.commit_id)
        self.assertEqual(next_plan.base_commit, approved.commit_id)
        self.assertEqual(next_plan.conflicts, {})
        result = commit_merge(store=store, decision=next_plan, reviewer="owner", resolutions={})
        self.assertEqual(result.versions[metric.id].payload, {"metric": "p90"})
        self.assertTrue({plan.left_commit, plan.right_commit} <= store.ancestors(result.commit_id))

    def test_collision_rejected(self):
        s, a = LineageStore(), anchor("units")
        initial = s.add(None, a, {"unit": "ms"})
        with self.assertRaisesRegex(IdentityError, "identity_collision"):
            s.add(initial.commit_id, replace(a, key="another entity"), {"unit": "ms"})
        self.assertEqual(s.all_commits(), [initial])
