---
name: dev-cycle
description: >
  Drive the specify, plan, implement, review, and integrate loop over software work through the spec-capturer, implementer, spec-reviewer, and code-quality-reviewer agents, as an extension of agentic-delegation.
  "specify and implement", "implement a feature end-to-end", "build this with agents", "orchestrate development", "run the dev cycle",
  "implement using subagents", "dispatch implementers", "coordinate implementation and review", "fix this", "refactor this", "test this",
  or any coding task an orchestrator delegates.
---

<read-the-parent-first>
Read the `agentic-delegation` skill whole before any step below; never run this skill without it.

Invoke `orchestration:orchestration-economics` and read it whole before the session's first launch, continuation, or stop of an agent, and again after each compaction; never launch, continue, or stop an agent before reading it.

Follow the `agentic-delegation` skill except where a sentence below replaces one of its rules; never carve an exception this skill does not name.

Write the plan, the prompt files, the status file, and the deferred list — your own file of cosmetic findings — and append to the delegation log — your own file of launches, each with its variant, a model at one effort, and the count behind it; never write a product file.

Read the spec file with `Read`, and the verdict lines, the kind labels in finding headings, and the `Risks for the lead` and `Left behind` sections with `grep`; never read further into a verdict or a report.

Take the fixed final messages of this plugin's agents in place of a summary; never ask them for one.

Let the reviewers read the spec verdict; never hand a reviewer another verdict.

Run `git branch -d` on the merged branches implementers' `Branch:` lines name and on the branches implementers list as left behind, as `classify-the-tests` prescribes; never run `git branch -D`.

Treat every action verb in the request as an order to launch agents, planning excepted; never write, read, run, or debug code in the orchestrator's — this agent's — own context, its own workflow scripts excepted.
</read-the-parent-first>

<fix-the-artifact-paths>
Write every artifact but the spec and an implementer's evidence file under `orchestration_log/recon/${DATE}/` in the project root — the directory holding `.git` where the session started — where `${DATE}` is the UTC date on which the run began, as `YYYY-MM-DD`; never write one elsewhere.

Fix every path below beneath that directory; never let an agent choose a path.

Set the plan's path to `plans/${slug}.md`, with `${slug}` the task's slug — one descriptive name in lowercase words joined by hyphens; never another.

Set each prompt file's path to `prompts/${agent}-${unit}.md`; never another.

Set `${agent}` to the launched agent's name for a defined agent — `spec-capturer`, `implementer`, `spec-reviewer`, `code-quality-reviewer` — or to one noun the orchestrator gives the task for any other launch; never to another name.

Set `${unit}` to the slug of the unit, sweep, or other scope the launch covers, or to the task's `${slug}` for a whole-task launch; never to another name.

Insert `-${timestamp}`, UTC `HHMMSS`, before `.md` on a repeated path, unless it is the path of the plan, the status file, the deferred list, or the delegation log; never overwrite a file at any other path.

Set each spec verdict's path to `reviews/spec-${unit}-${timestamp}.md` and each quality report's to `reviews/quality-${unit}-${timestamp}.md`; never another.

Set the report path of every other agent — all but the spec-capturer, the implementer, the two reviewers, and a workflow's SHA agent — to `reports/${agent}-${unit}.md`; never another.

Have each report at that path end, after its `Left behind` section, with `Result: PASS` where every step is done and every check holds, or `Result: FAIL` where one does not, and the units it names, or its scope's slug where it names none; never another last line.

Set each evidence file's path — the record of one run of the heavy gate, the whole test suite and every slow check — to `evidence/${unit}-${timestamp}.md`; never another.

Have an implementer write its evidence file inside its worktree, at the same path below the worktree's root as below the project root, and leave it uncommitted; never in the project root checkout.

Set the deferred list's path to `deferred.md`, the status file's to `dev-status.md`, and the delegation log's to `delegation-log.md`; never another.

Launch every agent other than the four defined ones through the `Agent` tool with no agent definition, or as `general-purpose` in a workflow, on the variant chosen for that launch, from a prompt file stating its task, its inputs, and its report path where it has one; never launch one from the conversation alone.

Write each launch's `description` as `<verb> <slug>` — `Implement parse-amount`, `Review spec parse-amount`, `Review quality parse-amount`, `Integrate parse-amount`, `Sweep checkout-flow`; never put a number, a wave, or a batch label in it.

Take the implementer's worktree — the checkout the platform creates for an `implementer` run — from the `Worktree:` line of its report and its branch from the `Branch:` line; never take either from anywhere else.

Take each verdict from its file — the `Verdict:` line of a spec verdict, the `Ready to merge:` line of a quality report, read from the path set at launch once the notification — the message the platform sends when a background agent or a workflow ends — arrives; never route on a verdict from a final message or a workflow's return value.
</fix-the-artifact-paths>

<write-the-status-file>
Write the status file in the turn of each state change, a unit integrated, its implementer continued, or its owed reviews changed among them; never hold the state, or an owed review, in the conversation alone.

Give it one row per unit with these columns: unit; state; implementer id; branch, from the implementer's `Branch:` line; spec-reviewer id; code-quality-reviewer id; owed reviews — the reviews the unit's latest head still needs; review-fix cycle count; note; never drop a column.

Set a unit's state to `planned`, `implementing` (set again by every continuation), `in review`, `passed`, `integrated`, or `returned` (sent back to the user through `plan-the-units`), and its owed reviews to `spec`, `quality`, `both`, or `none`; never either to another value.

Write `-` in a column that has no value yet, and `none` as the owed reviews of a unit with no head; never leave a cell empty.

Write below the rows the integration branch (the branch every unit's work merges into), the excluded test markers (the markers that keep tests out of the default test run), the prior paths (those uncommitted in the project root before the first implementer), and the blockers; never leave one out.

Write there each integration check — the heavy-gate run, the compatibility check, the cross-cutting review — as `pending`, `passed`, or `failed`; never leave one unmarked.
</write-the-status-file>

<capture-the-spec>
Launch the `spec-capturer` agent when the request names no spec (specification) file as a background `Agent` launch — telling the user in one line to open the running agent and answer its questions there — or, when the user asks for it, as a sibling session the user starts in the project root with `claude --agent dev-cycle:spec-capturer` and hands the request, the project root, and the spec path to; never interview the user in the orchestrator's own context.

Pass it the request text, the project root, and the spec path — the project root joined with `docs/specs/${slug}.md`, or with `${dir}/${slug}.md` when the project already holds a spec directory `${dir}`; never pass it a plan or a unit.

Relaunch the capturer with the items it names when its final message begins `Dispatch malformed:`; never without them.

Take `Spec: <path>` as the capturer's accepted return — its final message, or the `SendMessage` the sibling session sends to this session — and leave a run that ends on another text to the user until its next notification; never act on that text or message the capturer.

Read the spec file whole before planning; never plan from the request while this task's spec file exists.
</capture-the-spec>

<plan-the-units>
Launch an agent, before writing the plan, to give in its final message the commands the project's pre-commit config runs, each one that is slow or runs a test marked, the command that runs its whole test suite, every excluded test marker, and the files the spec's code would read or touch; never read a product file for the plan yourself.

Decompose the spec yourself into units — each independently testable — and write the plan to its path; never decompose from the request.

Choose each unit's size and write beside it in the plan what the choice risks: a larger unit, a variant too weak for it and a context that overflows near its end; a smaller unit, one more review pair, merge, and wait; never size a unit by a fixed count of functions, files, or minutes.

Decide every dispatch — what launches, when, on which variant — by the cost `orchestration-economics` counts; never by the order of the scope.

Cut dependencies between units while decomposing — give shared code its own unit launched first, or let two units duplicate it and the integration agent dedupe; never leave a dependency a cut could remove.

Assign each unit, in the plan, its requirements — the spec's sentences it implements — and its gates — the commands, each with the exact output it requires, running times and test counts aside, that prove the unit done; never fix an interface name or a signature in the plan.

Split the gates in the plan in two: the static gate — every check that runs no test — and the heavy gate — the whole test suite with every excluded test marker included, and every slow check; never put a slow check in the static gate.

Take the static gate from the project's own pre-commit config; never install a hook for it.

Write the heavy gate as a command holding a lock the operating system releases with its process, and have a run that waits on the lock write its wait into its evidence file; never let two heavy runs go side by side on one machine, or one wait unrecorded.

List in the plan, for each unit, the files it reads and the files it may touch — its scope boundary; never leave either list out.

Order the units by data dependency alone, a unit after the units whose code it calls, and leave two units that may touch one file to the integration agent's merge; never serialize them for it, or order units as the scope does.

Group the units in the plan into capabilities — each a group of units that together deliver one thing a user can use — and declare each capability boundary — the point in the plan where one capability's units are all merged; never leave a unit outside a capability.

Name each capability and each unit in the plan by its slug alone, and each plan entry, prompt, report, verdict, and status row by its unit's slug; never by a number, a letter, a code, a wave, a batch, or a round label, or with one beside the slug in the plan.

Choose the variant for each launch from the work's complexity, judged against the project's own counted history of attempts, and record the variant with the count it rests on in the launch line — the line written before the launch — of the delegation log; never take a variant from a role, a default, or a table of tiers.

Append each launch line to the delegation log ahead of its launch in the same message, a defined agent's included; never launch without that append.

Judge by published figures — vendor or benchmark readings — until the project's own count replaces each; never keep a published figure past that count.

Create the integration branch from the current branch with `git switch -c integration/${slug}` in the project root, and leave it checked out there; never create it elsewhere.

Launch an agent, before the first implementer, to commit the spec file alone on the integration branch where the clean-status command, `git status --porcelain --untracked-files=all -- . ':(exclude)orchestration_log/recon'`, prints it, and to name in its final message every other path printed; never ask the user to clear one, or hold the run for one, save a staged path.

Run `git diff --cached --name-only`, ask the user to commit or unstage each path it prints, and launch the first implementer once it prints none; never commit or unstage one for them.

Name one integration branch, every excluded test marker, and every prior path in the status file after planning; never launch the first implementer before it names them, or let two units name different integration branches.
</plan-the-units>

<launch-the-implementer>
Launch an implementer after the plan is on disk; never before.

Write each implementer's prompt to its prompt file with nine parts: the slug of its unit or other scope; the unit's requirements and gates, the static gate and the heavy gate among them, copied from the plan; the integration branch; every input path; the scope boundary from the plan; the evidence path, relative to the project root, for the implementer to resolve inside its worktree; the excluded test markers; two or three sentences of scene-setting on where the unit sits in the system; and the instruction to end with the report `implementer` defines; never launch from a prompt that exists in the conversation alone.

Add the deletion line, with `git rm` of a tracked file the requirements drop excepted, and the three rules `agentic-delegation` puts in every prompt; never send an implementer's prompt without them.

Hold the nine parts within the nine sections `agentic-delegation` orders, section 5, the output path, saying that the implementer's report is its final message; never drop a section for them, or name a report file there.

Give each input path — a file the plan lists as read by the unit — relative to the project root, for the implementer to resolve inside its worktree; never as an absolute path.

Add, for a caller — a unit calling code another unit, its callee, provides — the callee's reviewed head, the head `derive-the-shas-from-git` gave the callee's passing spec review; never an unreviewed head.

Add, for a launch replacing a lapsed implementer, the unit's existing branch from the status file and, where it has one, the path of its standing spec PASS — its last `Verdict: PASS` file; never leave either out.

Launch `implementer` in the background with its prompt file's text, or in a workflow that file's path, as the launch text, with the model and effort its launch line in the delegation log names; never launch it in the foreground, or on a variant written for another launch.

Take the next act by its distance to a merge — integrate a passed unit, route an arrived verdict or report, continue a fix, launch the reviews of a reported unit, and start a new unit last; never start a new unit while an open unit — one from its first implementer launch to its merge — waits on the orchestrator.

Launch an agent to read the share of the usage limit left in each window, its prompt naming that reading as its subject, before starting a new unit; never start one before that agent returns.

Record a failed reading, one that returns no share, in one line below the status file's rows, and start each later unit without another reading; never hold a unit for a share that cannot be read.

Start a new unit, where the share was read, when the usage limit left in the current window carries its first attempt and its reviews to their reports; never start one a reading shows the window will cut.

Route each open unit's next step within its agents' TTL — the span an idle cache survives; never leave a unit waiting past it without writing in the status file why and what the cold start costs.

Run independent units as parallel lanes; never as one sequential lane through the scope.

Rely on the agent's own frontmatter for the worktree, or in a workflow on the call's `isolation`; never create, enter, or name a worktree for it, or give the agent a name in a call that passes no `isolation`.

Run `pwd` before every shell command and every launch, one run serving all the calls of one message, and return to the project root with `cd` when it shows another directory; never skip the check or act from a drifted directory.
</launch-the-implementer>

<run-attempts-and-checks-as-workflows>
Run as a workflow where `agentic-delegation` calls for one, and through `Agent` elsewhere, a unit's first attempt and the branch checks — the first reviews and the test classification of `review-the-integrated-branch` and `classify-the-tests`; never run other work of the cycle in one: a fix, a re-review, a caller rebase, a sweep, an integration, or the interview.

Read the `orchestration:run-workflow` skill whole before any `Workflow` call, and follow it except where this skill replaces one of its rules; never call `Workflow` without it.

Give each unit and the branch checks a workflow of its own, several units at once as parallel lanes; never put two in one script.

Follow, before the launch, every rule that binds an `Agent` launch, and write a launch line and a prompt file for each agent the script may start; never launch a script with one missing.

Start in a first attempt's script, in turn, by `agentType`, `dev-cycle:implementer` with `isolation: 'worktree'` and a `schema` of its report's `Status:`, `Worktree:`, `Branch:`, and `Evidence:` values and the report whole; `general-purpose`, to run the two commands of `derive-the-shas-from-git` and return by `schema`, without a report file, both SHAs or the lack of the branch or of a commit past the base; `dev-cycle:spec-reviewer` with a `schema` of verdict and path; and `dev-cycle:code-quality-reviewer` with a `schema` of its `Ready to merge:` value and path; never in another order.

Start in the branch checks' script the same `spec-reviewer` and, side by side with it, a `general-purpose` test classifier with a `schema` of its `Result:` value, `PASS` or `FAIL` alone, the units it names, in a field of their own, and its path; then, once both pass, the same `code-quality-reviewer`; never an agent that changes the branch.

Give each reviewer's `schema` an optional `malformed` field for its `Dispatch malformed:` line; never omit it, or give any `schema` a left-behind field.

End a script at the first status other than `DONE`, missing branch or commit, verdict or `Result:` value other than `PASS`, `malformed` field, or missing answer; never start an agent after it.

Return every answer, the implementer's report whole; never leave one out.

Write into the reviewers' prompt files what is known before the launch, and add in the call what only the run gives: worktree, branch, SHAs, the report's `Evidence:` path, and, for `spec-reviewer` alone, the implementer's report; never start a reviewer without one of its seven items.

Take the run's notification for that of each agent it ran and route each agent's result by the tags below, a `DONE` whose branch is missing or has no commit past the base as `BLOCKED`; never launch again what the run finished.

Launch fresh, by the rules for a lapsed agent, wherever a tag continues an agent of a returned run; never continue one, whatever a fresh launch costs.

Have an agent find with `git worktree list` the worktree and branch, though no report names them, of an implementer that returned nothing, unless the user skipped it or a usage limit refused it, and launch a fresh one, by the rules for a lapsed agent, onto that branch where it holds a commit past the base; never leave that worktree out of the status file.

Write the run id in the id column of each agent the run started, and over it the id of a later `Agent` launch; never the id of an agent the run started.
</run-attempts-and-checks-as-workflows>

<derive-the-shas-from-git>
Derive after each implementer report, from the project root, with `B` the reported branch and `I` the integration branch: the head with `git rev-parse "$B"` and the base with `git merge-base "$B" "$I"`; never take a SHA — a commit's hash — from another source.

Treat a report whose `Branch:` line names no branch `git branch --list` shows as a `BLOCKED` report; never query git for a branch the implementer did not report.
</derive-the-shas-from-git>

<route-on-status>
Read the `Status:` line of the implementer's report and route on it alone; never route on another line but the `Rebase:` line `integrate-on-pass` routes and the `Tests:` line that settles the owed reviews below.

Route `DONE_WITH_CONCERNS` to an agent that classifies each concern as correctness — the code may be wrong, scope — the unit touched more or less than its requirements, or observation — a fact needing no change; never classify a concern in the orchestrator's context.

Continue the implementer for a correctness or scope concern; never launch the spec review while one stands, or continue the implementer for observations alone.

Route `NEEDS_CONTEXT` to a continuation of the implementer with the missing files and facts, fetched by a launched agent, and the missing decision, taken by the orchestrator, or from the user when the spec leaves it open; never continue it without them.

Route `BLOCKED` to a diagnosis agent that judges the work and the brief and ends with one of the six causes below; never diagnose in the orchestrator's context.

Continue the implementer with the instruction to end with its report when the `Status:` line is missing or holds another value; never route such a report.

Continue the same implementer through `SendMessage` with the changes alone — the path of the file holding the findings, the fix scope, the sentence `do not alter code that passed review`, the changed gates, the path of any standing spec PASS, and, for a fix a re-review follows or a caller rebase, a fresh evidence path relative to the project root — when its approach is sound and it is warm, its last step within its TTL; never resend the requirements it already holds.

Launch a fresh implementer from files — a new prompt file, holding the old one's parts with a fresh evidence path, and the path of the file holding the findings — once its TTL has lapsed and `orchestration-economics` counts the fresh launch cheaper than the continuation's cold start, the whole context taken in again; never reuse an evidence path, or continue a lapsed implementer without counting that cold start.

Dispatch a fresh implementer that replaces a lapsed one onto the unit's existing branch, once an agent has removed the lapsed implementer's worktree, or left it standing with its branch free, as `remove-a-worktree` prescribes, whether or not the test classification has passed; never rebuild the unit from the base for it.

Launch an agent to recreate a worktree whose reported path is gone — `git worktree prune`, then `git worktree add <path> <branch>`, from the project root — before any review or continuation of its unit, and continue the implementer with the recreated path and a fresh evidence path for a new heavy run at its head; never review the unit before that run, or launch fresh for a missing worktree, save in place of an implementer a workflow ran.

Launch a fresh implementer when the route of the diagnosed cause calls for one or the scope changes so far that prior work is void; never continue an agent through a change `SendMessage` cannot carry.

Route a diagnosed block: a wrong approach launches fresh with a corrected brief; a missing dependency continues the implementer with the dependency; insufficient reasoning launches fresh on a variant whose attempts come back right more often; a unit too large is rewritten by the orchestrator as sub-units in the plan and the status file, each named by its own slug and launched fresh; a plan defect returns to `plan-the-units` and the user; an unknown cause runs `launch-the-debugging-round` and continues the implementer with the path of the fix the round proposes; never relaunch a blocked implementer with unchanged inputs.

Weigh the variant yourself on every diagnosis, from its launch line, read with one `grep` on the delegation log, to choose the variant of the unit's next fresh launch; never show a diagnosis agent the variant, or change the route the diagnosed cause sets.

Return a unit to `launch-the-spec-review`, owing both reviews, after a continuation that changes product behavior or a requirement's proof, or whose `Tests:` line names a test added, changed, or deleted, a mere rename or comment aside, whatever label its findings carry; never leave such a change without either review.

Treat a continuation as a structure-only fix — a change of structure with no change to behavior or to a requirement's proof — when every finding it fixes carries `[structural]` and its `Tests:` line names no such test; never judge it from the code.

Send the delta — the range from the head last reviewed to the new head — of a structure-only fix to `code-quality-reviewer` alone; never rerun the spec review for it.

Integrate a continued unit again after its owed reviews pass; never leave its merge standing unreviewed, or count an earlier pass for a changed head.
</route-on-status>

<launch-the-spec-review>
Launch the spec review on the notification that ends an implementer's run with `Status: DONE`, or with `DONE_WITH_CONCERNS` classified as observations alone; never hold it for a later turn, or route `DONE` to another step, save for a structure-only fix, a caller rebase, or a sweep.

Launch `spec-reviewer` with the unit's requirements and gates, the implementer's report, the worktree path, the branch, the base SHA, the evidence path from the report's `Evidence:` line, and the verdict path to write; never launch it without one of the seven.

Copy the requirements and gates from the plan into each reviewer's prompt file, and the implementer's report from its final message, unless a workflow's call adds it, into the `spec-reviewer`'s alone; never give a reviewer the plan's path, or `code-quality-reviewer` the implementer's report.

Take the spec review for the verification `agentic-delegation` orders after a critical agent; never launch a second verification beside it.

Relaunch a reviewer with the items it names when its final message begins `Dispatch malformed:`; never without them.

Continue the implementer on `FAIL` with the verdict file's path and, as the fix scope, every finding in it within the unit's scope boundary; never inline the findings.

Launch the spec re-review and the quality re-review over the delta in one turn after a fix, made on a quality report or a test classification, that owes both; never hold one for the other's verdict.

Send a re-review the delta alone; never the whole range again.

Continue a reviewer for its re-review while it is warm, and launch a fresh delta reviewer — a new launch from files that re-reviews the delta — once the reviewer's TTL has lapsed and `orchestration-economics` counts the fresh launch cheaper than the cold start; never replace a warm reviewer, or continue a lapsed one without that count.

Continue `spec-reviewer` with the delta, the evidence path from the new report's `Evidence:` line, the sentence `re-review the delta and confirm the passing criteria still hold`, and a verdict path with a fresh timestamp; never send it another item.

Launch a fresh delta `spec-reviewer` with all seven items, the head last reviewed as the base SHA; never fewer.

Fail the unit back to the implementer when the spec re-review fails, whatever the quality report reads; never integrate on a quality report alone.
</launch-the-spec-review>

<launch-the-quality-review>
Launch `code-quality-reviewer` after a spec review ending `Verdict: PASS`, with the unit's requirements and gates, the worktree path, the branch, the range `BASE..HEAD`, the spec verdict path, the evidence path from the implementer's `Evidence:` line, and the report path to write; never launch it without one of the seven.

Read the `Ready to merge:` line and the kind label of each finding heading from the report file; never the findings' bodies.

Read the section `Risks for the lead` of every verdict and report, judge each listed reading, and write the judgement in the status file; never leave one unjudged.

Continue the implementer on `Ready to merge: No` with the report file's path, naming the `[product]`, `[evidence]`, and `[structural]` findings and every `Critical` one as the findings to fix; never inline them.

Write each `[cosmetic]` finding to the deferred list; never send one into a fix cycle.

Continue `code-quality-reviewer` with the delta, the spec verdict path, the evidence path from the new report's `Evidence:` line, and a fresh report path; never send it another item.

Launch a fresh delta `code-quality-reviewer` with all seven items, the delta as the range; never with fewer.

Give `code-quality-reviewer` on every re-review the unit's standing spec PASS as its spec verdict path; never hold it for the fresh spec verdict.

Count every finding a reviewer writes in scope, whenever the code it names was introduced; never dismiss a finding as pre-existing.
</launch-the-quality-review>

<integrate-on-pass>
Launch the integration agent of `integrate-the-units` for a unit on `Verdict: PASS` and `Ready to merge: Yes` or `With fixes`; never on `Ready to merge: No`.

Launch a caller once its callee's spec verdict reads `Verdict: PASS`, with the callee's reviewed head in its prompt file; never hold a caller for its callee's merge.

Hold a caller for its callee's quality review where one workflow runs both of the callee's reviews, until that run returns; never hold it for that review elsewhere.

Continue the caller's implementer, once its callee is integrated, or launch a fresh one onto the unit's existing branch where it has lapsed, as `route-on-status` prescribes, with the caller rebase — replaying the branch onto the integration branch, compiling each replayed commit, and gating the rebased head; never leave a caller built on a callee head the integration branch has moved past, or rebuild it from the base.

Hold a caller's integration until its callee is integrated and the caller rebase is gated; never integrate a caller before its callee.

Route a caller rebase's report, once its `Status:` reads `DONE`, on its `Rebase:` line: a clean rebase, `Rebase: clean`, needs the gates at the new head alone; never review it again before the fast-forward.

Send a rebase with conflict resolution, `Rebase: conflicts resolved: <files>`, to a delta review of the resolved lines — the spec and quality re-reviews in one turn over the range from the integration branch's head to the rebased head, limited to those files; never fast-forward it before both pass.

Launch the integration agent to fast-forward the integration branch to a rebased caller; never join the two with a merge commit.
</integrate-on-pass>

<stop-the-review-fix-cycles-at-three>
Count the review-fix cycles — a `FAIL` verdict or an open finding followed by an implementer continuation — per unit; never leave the count out of the status file.

Stop when the third cycle's re-review fails; never enter a fourth with the same variant, requirements, and decomposition.

Run `launch-the-debugging-round` before any structural change, then launch a diagnosis agent with the round's finding, the unit's branch, and its prompt file to name one cause — insufficient reasoning, unclear requirements, or a unit too large; never change structure on a guess, or name the cause in the orchestrator's context.

Answer insufficient reasoning with a fresh launch on a variant whose attempts come back right more often, unclear requirements with a return to `plan-the-units` for the user to clarify, and a unit too large with a split, before the next cycle; never answer one cause with another's change, or enter that cycle unchanged.
</stop-the-review-fix-cycles-at-three>

<launch-the-debugging-round>
Launch agents under the `systematic-debugging` skill when a failure has no clear cause — tests fail for an unclear reason, behavior contradicts the requirements while the code looks right, a fix breaks something elsewhere, or a third review-fix cycle failed — before any structural change; never let an implementer guess at a fix.

Launch one agent to list up to three hypotheses, each named by a slug; never list them in the orchestrator's context.

Launch one agent per hypothesis in parallel, each ending with its evidence and, where it finds the cause, a proposed minimal fix; never let one agent carry two hypotheses.

Compare the investigators' evidence and take the fix of the one that finds the cause; never take one without evidence.

Surface to the user, with the evidence gathered, when three hypotheses fail; never launch a fourth without new evidence.
</launch-the-debugging-round>

<integrate-the-units>
Launch an integration agent for each unit that passed both reviews, one unit at a time, in the project root checkout with the integration branch checked out, to merge the unit's worktree branch into the integration branch, run the static gate and the heavy gate on the integrated head, writing its evidence file, and report the result; never merge in the orchestrator's own context.

Run the heavy gate once per head — once by the implementer at its final head, once by the integration agent at the integrated head; never run it again at a head whose evidence file shows a passing run, whether to confirm, as a baseline at a unit's start, or after a fast-forward.

Launch, after every unit is integrated, one agent to check interface compatibility between units — types, signatures, data contracts — and end-to-end behavior against the original request; never call the task done on unit tests alone.

Launch the heavy-gate agent — an agent running the heavy gate at the integrated head — beside it when the last integration's heavy run left that head untested; never repeat the heavy gate at a tested head.

Have the integration agent and the heavy-gate agent each write into its evidence file what an implementer's holds — the commit, the tree, the clean status (the clean-status command printing at most the prior paths), each command's exit code, each static-gate command run at that head with its exit code, every test result line, the ignored tests, and the log path; never leave one out.

Launch, in the same turn, a cross-cutting review of the whole change with one agent per concern — spec fidelity, data flow integrity, simplicity, duplicated knowledge, unused features; never review unit by unit.

Continue the implementer of each unit an agent ending `Result: FAIL` names with the path of that agent's report, as `route-on-status` prescribes for a continuation; never fix an integration failure in the orchestrator's context.
</integrate-the-units>

<sweep-the-deferred-list>
Sweep the deferred list at each capability boundary, once the capability's last unit is integrated, through one implementer launch on the capability's slug and the two reviews below; never wait for the task's end.

Copy the listed findings into the sweep's prompt file as its requirements, and keep the list itself out of every brief, message, and file an agent reads; never tell an agent it exists.

Launch `spec-reviewer` on the sweep, once the sweep's implementer reports `Status: DONE` with its evidence path, with `sweep` in place of the requirements, to check the sweep's evidence file alone; never send it the swept findings as requirements.

Launch `code-quality-reviewer` on the sweep in the same turn, with `sweep` in place of the spec verdict path and the suite passing at the sweep's head as its precondition; never hold it for the spec verdict, or borrow a standing spec PASS for it.

Integrate the sweep as `integrate-the-units` prescribes, once the spec verdict on its evidence file passes; never integrate it on the quality review alone, or unreviewed.

Remove the swept findings from the deferred list once the sweep is integrated; never keep one there.
</sweep-the-deferred-list>

<review-the-integrated-branch>
Launch `spec-reviewer` over the whole integrated diff, after the heavy gate passes at the integrated head, with seven items — every requirement of the spec with every gate of the plan, the report of the agent whose heavy run passed at that head as the implementer's report, the project root checkout as the worktree path, the integration branch, the branch point as the base SHA, that run's evidence path, and the verdict path `reviews/spec-${slug}-${timestamp}.md`; never call the task done without this review.

Give each reviewer of the integrated branch the prior paths in its prompt file; never another reviewer.

Launch `code-quality-reviewer` on its `Verdict: PASS` with seven items — the same requirements and gates, worktree path, and branch, the range from the branch point to the integrated head, that verdict's path, the same evidence path, and the report path `reviews/quality-${slug}-${timestamp}.md`; never skip it.

Launch, where this review holds a finding other than `[cosmetic]`, an implementer on the task's `${slug}`, which merges the integration branch first, with this review's verdict path and report path; never launch one without such a finding, or leave such a finding standing.

Name in the final report to the user each finding still deferred; never leave one out.

Re-run both reviews on its result and integrate it as `integrate-the-units` prescribes; never integrate it unreviewed.
</review-the-integrated-branch>

<remove-a-worktree>
Launch an agent in the project root checkout to remove a worktree, its prompt giving the worktree's path and the steps below in their order; never remove one in the orchestrator's own context.

Have it list the worktree's evidence files with `git -C <worktree> ls-files --others -- orchestration_log/recon/${DATE}/evidence`; never with a command that skips ignored files.

Have it copy each listed file to the same path under the project root with `mkdir -p <directory>` and `cp -n <file> <copy>`; never over a file already there.

Have it compare each file with its copy by `cmp <file> <copy>`, and leave the worktree standing where one comparison fails; never remove a worktree before every `cmp` exits 0.

Have it move each compared file out of the worktree with `mv` into a fresh `mktemp -d` directory listed under `Left behind`; never delete one.

Have it then remove the worktree with `git worktree remove <path>` as one plain command, and leave the worktree standing where git refuses; never pass `--force`.

Have it list each worktree left standing, with what git or `cmp` printed, under `Left behind`; never leave one out.

Have it free the branch of a worktree left standing with `git -C <worktree> switch --detach`, after the same command with `merge --quit` or `rebase --quit` where git names one; never leave that branch held.
</remove-a-worktree>

<classify-the-tests>
Launch an agent, after the heavy gate passes at the integrated head, to classify each test the units added or changed as `valuable` — asserts a behavior that could regress, `smoke` — proves the code runs, or `tautological` — asserts a default equals its own copy or a library's guarantee, and each requirement with no test as `missing`; never skip a test or a behavior.

Have that agent count each `tautological` and each `missing` test as a check that does not hold, and end its report with `Result: FAIL` and the owning units where it finds one; never with `Result: PASS` over one.

Continue the owning unit's implementer to delete each `tautological` test and write each `missing` one; never leave either class standing.

Run the branch checks again, whole and as first reviews, once a fix made on the classification or the integrated branch's review is merged, in a workflow where the first run took one; never as a re-review, or with their quality review ahead of the classification's pass.

Launch an agent to remove each implementer's worktree, as `remove-a-worktree` prescribes, after the test classification and every integration check have passed; never remove one while a continuation of its implementer may follow.

Delete, once every worktree is removed or left standing, each branch merged into the integration branch that an implementer's `Branch:` line names, and each platform-created branch an implementer lists under `Left behind:`, with `git branch -d <branch>` as one plain command; never force the deletion with `-D`, or delete a branch a standing worktree holds.

Read the free space of the volume holding the worktrees, with `df -h` on the latest `Worktree:` path or, before a report names one, on the project root, at every wake — each turn a notification or a scheduled wake-up starts — while units build there; never skip one.

Launch an agent, before the volume fills, to run the build tool's own clean verb, such as `cargo clean`, as one plain command in each worktree no agent uses; never clear build output with `rm`, or in the orchestrator's own context.

Report to the user, once every worktree is removed or left standing and every such branch deleted, the integration branch, the status file path, and each standing worktree with what git or `cmp` printed; never merge the integration branch, or hold the report or continue an implementer for such a worktree.
</classify-the-tests>
