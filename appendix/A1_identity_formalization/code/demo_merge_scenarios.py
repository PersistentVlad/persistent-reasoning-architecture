# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Three independent checks of identity across branches."""

from dataclasses import replace

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "A1_identity_formalization.code"

from .identity import IdentityAnchor, IdentityError
from .lineage_store import LineageStore
from .merge_engine import MergeError, commit_merge, three_way_merge_analysis


def anchor(key):
    return IdentityAnchor.create(kind="decision", namespace="latency-study", key=key)


def branches(*, divergent):
    store = LineageStore()
    metric = anchor("reported-metric")
    base = store.add(None, metric, {"metric": "median"})
    if divergent:
        left = store.revise(base.commit_id, metric.id, {"metric": "p95"})
        right = store.revise(base.commit_id, metric.id, {"metric": "p99"})
    else:
        left = store.add(base.commit_id, anchor("unit"), {"unit": "ms"})
        right = store.add(base.commit_id, anchor("window"), {"runs": 20})
    plan = three_way_merge_analysis(store=store, left_head=left.commit_id, right_head=right.commit_id)
    return store, metric, plan


def main():
    store, metric, plan = branches(divergent=False)
    print("1. Independent additions")
    merged = commit_merge(store=store, decision=plan, resolutions={}, reviewer="lab lead")
    print(f"conflicts={len(plan.conflicts)} artifacts={len(merged.versions)} parents={len(merged.parents)}")

    store, metric, plan = branches(divergent=True)
    print("2. Two revisions of the same decision")
    print(f"median -> p95 | p99   conflicts={len(plan.conflicts)} {plan.conflicts[metric.id]}")
    try:
        commit_merge(store=store, decision=plan, resolutions={}, reviewer="lab lead")
    except MergeError as exc:
        print(f"BLOCKED {exc}   commits={len(store.all_commits())}")
    approved = commit_merge(store=store, decision=plan, resolutions={metric.id: "accept_left"},
                            reviewer="lab lead")
    result = approved.versions[metric.id]
    print(f"APPROVED {result.payload['metric']}   artifact={metric.key} "
          f"parents={len(result.parent_version_ids)} commits={len(store.all_commits())}")

    print("3. A different entity claims the registered ID")
    try:
        store.add(approved.commit_id, replace(metric, key="sample-count"), {"count": 10})
    except IdentityError as exc:
        print(f"BLOCKED {exc}   commits={len(store.all_commits())}")


if __name__ == "__main__":
    main()
