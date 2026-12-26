# A0 · Invariants

1. Bootstrap creates the first version. Binding one writer closes bootstrap. Inference receives a detached snapshot with no reference to the writer.

2. A proposal names the motif and the exact base version observed. A missing motif, stale base, unchanged payload or malformed structure fails validation.

3. Each motif has a nonempty list of distinct tensions, a list of structural relations and a text note. The gate authorizes the host-supplied iteration.

4. Validation and rejection leave every version intact. Acceptance appends a child of the current head with the same motif ID. Reading, editing or retaining returned data cannot alter stored payloads or metadata.

## Executable interface

The article’s submission step is `WriteBarrier.submit(proposal, iteration=i)`. The host supplies the review iteration. `RevisionProposal.base_version_id` preserves the original parent even if another revision arrives first.

[Claims and tests](claims.md) · [Entry point](code/run_minimal_loop.py)
