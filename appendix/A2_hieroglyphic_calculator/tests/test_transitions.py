# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Integration checks inside A2, including direct writes and orchestrated writes."""

import unittest

from appendix.A2_hieroglyphic_calculator.code.src.checker import check_candidate
from appendix.A2_hieroglyphic_calculator.code.src.invariants import (
    MAX_DEPTH, MAX_NODES, SCOPE, InvariantViolation, envelope_ok,
)
from appendix.A2_hieroglyphic_calculator.code.src.orchestrator_stub import A2Orchestrator
from appendix.A2_hieroglyphic_calculator.code.src.state import (
    InMemoryLineageStore, expr_add, expr_const, expr_mul, make_candidate_state,
)
from appendix.A2_hieroglyphic_calculator.code.src.transforms import (
    CombineConstantsAdd, CombineConstantsMul, NormalizeOrdering, apply_transform_to_candidate,
)


def addition(*values):
    return expr_add([expr_const(x) for x in values])


def product(*values):
    return expr_mul([expr_const(x) for x in values])


class TestTransitions(unittest.TestCase):
    def setUp(self):
        self.store = InMemoryLineageStore()
        self.ns = "lab"
        self.original = expr_mul([addition(2, 2), expr_const(3)])
        self.base = self.store.bootstrap(self.ns, SCOPE, self.original)

    def candidate(self, payload, tid="normalize:consts_last"):
        return make_candidate_state(scope=SCOPE, payload=payload,
                                    parent_id=self.base.state_id, transform_id=tid)

    def rejected(self, candidate, reason):
        before = self.store.head(self.ns)
        with self.assertRaisesRegex(InvariantViolation, reason):
            self.store.commit(self.ns, candidate)
        self.assertEqual(self.store.head(self.ns), before)
        with self.assertRaises(KeyError):
            self.store.get("state_002")

    def test_only_registered_transitions(self):
        self.rejected(self.candidate(expr_const(12), "unlisted_step"), "FORBIDDEN_TRANSFORM_ID")
        self.rejected(self.candidate(expr_const(12), "solve_eval_all"), "FORBIDDEN_TRANSFORM_ID")
        self.rejected(self.candidate(expr_const(12)), "TRANSITION_MISMATCH")
        self.rejected(self.candidate(addition(7, 5), "flatten:add"), "TRANSITION_MISMATCH")
        self.rejected(self.candidate(self.original), "NO_CHANGE")

    def test_provenance(self):
        candidate = self.candidate(self.original)
        self.assertFalse(check_candidate(candidate).ok)
        candidate["meta"]["parent_id"] = "absent"
        self.rejected(candidate, "PARENT_MISMATCH")
        self.rejected(dict(candidate, scope="A2:unrelated"), "INVALID_SCOPE")
        with self.assertRaisesRegex(InvariantViolation, "ALREADY_INITIALIZED"):
            self.store.bootstrap(self.ns, SCOPE, expr_const(0))

    def test_bounds_at_commit(self):
        deep = expr_const(1)
        for _ in range(MAX_DEPTH - 1):
            deep = expr_add([deep, expr_const(1)])
        self.assertTrue(envelope_ok(deep))
        self.rejected(self.candidate(expr_add([deep, expr_const(1)])), "DEPTH_LIMIT")
        self.assertTrue(envelope_ok(addition(*range(MAX_NODES - 1))))
        self.rejected(self.candidate(addition(*range(MAX_NODES))), "NODE_LIMIT")
        self.rejected(self.candidate(addition(-1, 1)), "NEGATIVE_CONST")
        self.rejected(self.candidate(addition(True, 1)), "NON_INT_CONST")
        self.rejected(self.candidate(addition(1.0, 2)), "NON_INT_CONST")
        self.rejected(self.candidate(addition(10_000_001, 2)), "CONST_TOO_LARGE")
        self.rejected(self.candidate(expr_add([{}, None])), "UNKNOWN_NODE_TYPE")

    def test_bootstrap_and_reads(self):
        with self.assertRaisesRegex(InvariantViolation, "NEGATIVE_CONST"):
            self.store.bootstrap("invalid", SCOPE, addition(1, -2))
        self.original["args"].clear()
        self.base.payload["args"].clear()
        self.store.head(self.ns).payload["args"].clear()
        self.assertEqual(len(self.store.head(self.ns).payload["args"]), 2)

    def test_accepted_steps_and_stale_parent(self):
        for transform, start, expected in (
            (NormalizeOrdering(), addition(2, 1), addition(1, 2)),
            (CombineConstantsAdd(), addition(2, 3, 4), addition(5, 4)),
            (CombineConstantsMul(), product(2, 3, 4), product(6, 4)),
        ):
            with self.subTest(transform=transform.transform_id):
                store = InMemoryLineageStore()
                base = store.bootstrap("test", SCOPE, start)
                proposal = apply_transform_to_candidate(
                    transform=transform, scope=SCOPE, payload=base.payload, parent_id=base.state_id,
                )
                new = store.commit("test", proposal)
                self.assertEqual(new.meta["parent_id"], base.state_id)
                self.assertEqual(new.payload, expected)
                proposal["payload"]["args"].clear()
                new.payload["args"].clear()
                self.assertEqual(store.head("test").payload, expected)
                with self.assertRaisesRegex(InvariantViolation, "PARENT_MISMATCH"):
                    store.commit("test", proposal)
                self.assertEqual(store.get(base.state_id), base)

    def test_reduction_preserves_root(self):
        for transform, node in ((CombineConstantsAdd(), addition(2, 2)),
                                (CombineConstantsMul(), expr_mul([expr_const(2), expr_const(3)]))):
            self.assertEqual(transform.apply(node)[0], node)

    def test_proposer_cannot_supply_an_implementation(self):
        class Proposal:
            transform_id = "unlisted_step"

            def propose_next_transform(self, head):
                head.payload["args"].clear()
                return self

            def apply(self, payload):
                raise AssertionError("proposer code ran as a registered operation")

        proposal = Proposal()
        orch = A2Orchestrator(store=self.store, namespace=self.ns, proposer=proposal)
        self.assertFalse(orch.step()[0])
        proposal.transform_id = "normalize:consts_last"
        self.assertFalse(orch.step()[0])
        self.assertEqual(self.store.head(self.ns), self.base)
