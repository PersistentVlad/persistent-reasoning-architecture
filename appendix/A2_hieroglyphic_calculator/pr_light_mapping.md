# A2 · Mapping to PR Light

[PR Light](https://github.com/PersistentVlad/persistent-reasoning-light/tree/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6) is the intermediate integration prototype for this research. This mapping refers to revision `d04be3e`. This workshop runs independently.

A2 illustrates domain-specific checks before persistence. PR Light [filters proposed artifacts](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning-engine/core/artifact_filter.py) and applies [deterministic acceptance rules](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_governance_light/acceptance.py). Its [working-context view](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_brain_storage/tools/rebuild.py) lists stored references. The arithmetic envelope and replay rules belong to A2 alone.

## Example

A card proposing `12` could have valid fields. A2 asks a separate question about how that value was obtained. An application that needs this guarantee must validate the transition before persisting the outcome.

[Local guarantees](claims.md) · [Limits](limitations.md)
