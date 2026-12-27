---
name: run-as-workflow
description: >
  Script a dev cycle's first attempts and branch checks as workflows.
  "run the dev cycle as a workflow", or any turn of a dev cycle about to call the `Workflow` tool.
---

<read-the-parents-first>
Read the `dev-cycle` and `orchestration:run-workflow` skills whole, and follow both except where a sentence below replaces one of their rules; never call `Workflow` for this cycle without both.
</read-the-parents-first>

<choose-the-work>
Give a workflow of its own to each unit's first attempt and to the branch checks — the first reviews of `review-the-integrated-branch` and the classification of `classify-the-tests`; never put two in one script.

Run all other work of the cycle through `Agent`; never script a fix, a re-review, a caller rebase, a sweep, or an integration.

Hold a caller until the run that holds its callee's reviews returns; never launch it on the spec verdict alone.
</choose-the-work>

<order-the-agents>
Start in a first attempt, in turn, `dev-cycle:implementer` with `isolation: 'worktree'`, a `general-purpose` SHA agent for the two commands of `derive-the-shas-from-git`, `dev-cycle:spec-reviewer`, and `dev-cycle:code-quality-reviewer`; never in another order.

Start in the branch checks `dev-cycle:spec-reviewer` beside a `general-purpose` test classifier, then `dev-cycle:code-quality-reviewer`; never start the last before both pass.

End the script at the first missing answer, missing SHA, status other than `DONE` or `DONE_WITH_CONCERNS`, or verdict other than `PASS`; never start an agent after it.
</order-the-agents>

<ask-for-the-answers>
Say in each prompt that the structured answer stands in for the final message the agent's definition orders; never leave both orders standing.

Ask by `schema`, beside the fields `run-workflow` orders, the implementer for its `Worktree:`, `Branch:`, and `Evidence:` values and its whole report, for the script to return; the SHA agent for both SHAs, in place of a file; a reviewer for any `Dispatch malformed:` line; and the classifier for `FAIL` where it marks anything `tautological` or `missing`; never for less.
</ask-for-the-answers>

<fill-the-calls>
Let the implementer's call permit it to read its prompt file outside its worktree; never paste that file's text.

Add to each reviewer's call what the run gave — worktree, branch, SHAs, and `Evidence:` path — and to `spec-reviewer`'s alone the implementer's report; never start a reviewer without its seven items.
</fill-the-calls>
