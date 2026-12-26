# A1 · Mapping to PR Light

[PR Light](https://github.com/PersistentVlad/persistent-reasoning-light/tree/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6) is the intermediate integration prototype for this research. This mapping refers to revision `d04be3e`. This workshop runs independently.

A1 separates logical identity from change history. In the PR Light benchmark path, [the acceptance rule](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_governance_light/acceptance.py) returns `duplicate_id` for a repeated card ID, even when its summary changes. [Storage](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_brain_storage/tools/persist.py) refuses to overwrite an existing artifact. [Governance Light](https://github.com/PersistentVlad/persistent-reasoning-light/blob/d04be3e99fbe3407bb6b5f2e13aa443a07f54de6/reasoning_governance_light/README.md) leaves merge policy to a broader implementation.

## Example

A median decision and a p95 proposal with distinct card IDs can both exist. Accepting the second record alone does not establish that it supersedes the first. A1 makes the review and lineage explicit without changing the PR Light card schema.

[Local guarantees](claims.md) · [Limits](limitations.md)
