# Working Context example

A coauthor suggests shortening “PR Light” to “PR” in a paper. The next day, a new assistant writes the abstract. Which name should it use?

Open [working_context.json](views/working_context.json) and look up the IDs under `decisions` and `constraints`. The [naming decision](brain/decisions/pr_dec_terms.json) gives the agreed name. The [approval rule](brain/constraints/pr_con_approval.json) explains why the suggestion alone leaves it in force.

> We introduce PR Light, an experimental prototype of Persistent Reasoning.

## All six cards

| Card | Role in this example |
|---|---|
| [Task](brain/tasks/pr_task_intro.json) | Help a new collaborator use the project’s terms consistently. |
| [Decision](brain/decisions/pr_dec_terms.json) | Distinguish the architecture from its prototype. |
| [Constraint](brain/constraints/pr_con_approval.json) | Preserve the agreed name until an approved change takes effect. |
| [Procedure](brain/procedures/pr_proc_revision.json) | Check which revision applies. |
| [Procedure](brain/procedures/pr_proc_reference_expansion.json) | Review external references with the user’s permission. |
| [Issue](brain/issues/pr_issue_handoff.json) | Do cards help an assistant distinguish a suggestion from a decision? |

The PR Light alpha (`d04be3e`) lists all six IDs by type and leaves `active_task` set to `null`. We selected the two cards for this sentence by hand. The empty `relations/` and `runtime/` directories preserve the layout that PR Light expects when loading the example.

[Return to the walkthrough in Part 2](../Context_Brief_Introduction_in_Persistent_Reasoning_Part2.md#working-context-example)
