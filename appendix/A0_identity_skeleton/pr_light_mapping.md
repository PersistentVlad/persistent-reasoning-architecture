# A0 · Mapping to PR Light

[PR Light](https://github.com/PersistentVlad/persistent-reasoning-light/tree/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6) is the intermediate integration prototype for this research. This mapping refers to revision `d04be3e`. This workshop runs independently.

A0 models a sole write path for revisions. PR Light separates [suggestion filtering](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning-engine/core/artifact_filter.py), [deterministic acceptance](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_governance_light/acceptance.py) and [storage](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_brain_storage/tools/persist.py). A filter verdict tells the host whether a draft can advance. Human approval and the A0 iteration schedule are outside those checks.

## Example

A new naming suggestion can enter the review process. It takes an explicit decision by the responsible party to change the naming agreement.

[Local guarantees](claims.md) · [Limits](limitations.md)
