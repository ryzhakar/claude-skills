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

Follow `agentic-delegation` except where a sentence below replaces one of its rules; never carve an exception this skill does not name.

Load `dev-cycle:run-as-workflow` where `agentic-delegation` calls for a workflow — one script that starts several agents; never call `Workflow` for this cycle without it.

Treat every action verb in the request, planning excepted, as an order to launch agents; never write, read, run, or debug code yourself, in this agent's — the orchestrator's — own context (the text a model holds).

Write yourself the plan, the prompt files (each one agent's orders in writing), the status file (the cycle's state), and the deferred list, your own file of the findings (faults `spec-reviewer` or `code-quality-reviewer` reports) labelled `[cosmetic]`; never write a product file, one the work builds, checks, or researches.

Read with `grep`, in a spec verdict (`spec-reviewer`'s file) or a report, the `Verdict:`, `Ready to merge:`, or `Result:` line, the kind label (`[product]`, `[evidence]`, `[structural]`, or `[cosmetic]`) in each finding heading, and the `Risks for the lead` and `Left behind` sections; never read further into one.

Take the fixed final messages of this plugin's agents in place of a summary; never ask them for one.

Let the reviewers, `spec-reviewer` and `code-quality-reviewer`, read the spec verdict; never hand a reviewer another verdict.
</read-the-parent-first>

<fix-the-artifact-paths>
Write every artifact but the spec (the file of the work's requirements) under `orchestration_log/recon/${DATE}/`, `${DATE}` being the UTC date the cycle began, as `YYYY-MM-DD`, in the project root (the directory holding `.git` where the session started) or, for an implementer's evidence file (the record of one run of the heavy gate, the whole test suite and every slow check), in its worktree (the checkout Claude Code creates for an `implementer` run); never write one elsewhere.

Fix each path below, beneath `orchestration_log/recon/${DATE}/`, yourself; never let an agent choose one.

Set the plan's path to `plans/${slug}.md`, `${slug}` being the task's slug — one descriptive name in lowercase words joined by hyphens; never another.

Set each prompt file's path to `prompts/${agent}-${unit}.md`; never another.

Set `${agent}` to the launched agent's name for a defined agent — `spec-capturer`, `implementer`, `in-place-implementer`, `spec-reviewer`, `code-quality-reviewer` — or, for any other launch, to one noun you give its work; never to another name.

Set `${unit}` to the slug of the scope the launch covers, such as a unit (one independently testable part of the work) or a sweep (the fix of the deferred list's findings), or to the task's `${slug}` for a whole-task launch; never to another name.

Insert `-${timestamp}`, UTC `HHMMSS`, before `.md` on a repeated path but the plan's, the status file's, the deferred list's, or the delegation log's (your own file of launches); never overwrite a file but those four.

Set each spec verdict's path to `reviews/spec-${unit}-${timestamp}.md`; never another.

Set the path of each quality report, `code-quality-reviewer`'s file, to `reviews/quality-${unit}-${timestamp}.md`; never another.

Set each evidence file's path to `evidence/${unit}-${timestamp}.md`; never another.

Set the deferred list's path to `deferred.md`; never another.

Set the status file's path to `dev-status.md`; never another.

Launch every agent but the five defined ones through the `Agent` tool with no agent definition; never with one.

Set the report path of every other agent — all but `spec-capturer`, `implementer`, and `in-place-implementer`, which report in their final messages, and the two reviewers, which report in their verdict and report files — to `reports/${agent}-${unit}.md`; never another.

Have each report there end, after its `Left behind` section, with `Result: PASS` where every step is done and every check holds, or `Result: FAIL` where one does not, and the units it names, or its scope's slug where it names none; never with another last line.

Open each launch's `description` with the verb of its act, as in `Implement parse-amount`, `Review spec parse-amount`, `Review quality parse-amount`, `Integrate parse-amount`, `Sweep checkout-flow`; never with another.

Take the implementer's worktree from its report's `Worktree:` line and its branch from the `Branch:` line; never take either from elsewhere.

Take each verdict — a spec verdict's `Verdict:` line, a quality report's `Ready to merge:` line — from the file at the path set at launch, once the notification — Claude Code's message that a background agent has ended — arrives; never from a final message.
</fix-the-artifact-paths>

<write-the-status-file>
Write the status file after each state change; never hold the state in the conversation alone.

Give it one row per unit with these columns: unit; state; implementer id; branch; spec-reviewer id; code-quality-reviewer id; owed reviews (those the unit's head, its branch's last commit, still needs); count of review-fix cycles (each an implementer continuation, a `SendMessage` after the agent's run has ended, that follows a `FAIL` verdict or an open finding); note; never drop a column.

Write a unit's owed reviews in the turn a report, verdict, or continuation changes them; never leave one untracked.

Set a unit's state to `planned`, `implementing` (set again by every continuation), `in review`, `passed`, `integrated`, or `returned` (sent back to the user through `plan-the-units`); never to another value.

Set its owed reviews to `spec`, `quality`, `both`, or `none`, a unit with no head taking `none`; never to another value.

Write `-` in a column that has no value yet; never leave a cell empty.

Write below the rows each integration check of `integrate-the-units` — the heavy-gate run, the compatibility check, the cross-cutting review — as `pending`, `passed`, or `failed`; never leave one unmarked.

Write there the blockers; never omit one.
</write-the-status-file>

<capture-the-spec>
Launch `spec-capturer` with `Agent` in the background when the request names no spec file; never interview the user yourself.

Tell the user in one line to open that running agent and answer its questions there; never launch it without that line.

Have the user, when they ask for a sibling session — one they open in the project root with `claude --agent dev-cycle:spec-capturer` and hand the request, the project root, and the spec path — start the capturer there instead; never choose that form unasked.

Pass the capturer the request text, the project root, and the spec path — the project root joined with `docs/specs/${slug}.md`, or with `${dir}/${slug}.md` when the project already holds a spec directory `${dir}`; never a plan or a unit.

Relaunch the capturer with the items it names when its final message begins `Dispatch malformed:`; never without them.

Take `Spec: <path>` as the capturer's accepted return — its final message, or the `SendMessage` the sibling session sends to this one; never act on an end of its run that returns another text.

Leave such an end to the user until the capturer's next notification; never message the capturer.

Read the spec file whole with `Read` before planning; never plan from the request while this task's spec file exists.
</capture-the-spec>

<plan-the-units>
Launch an agent, before writing the plan, to give in its final message the commands the project's pre-commit config runs, each slow or test-running one marked, the command that runs its whole test suite, every excluded test marker (one keeping tests out of the default test run), and the files the spec's code would read or touch; never read a product file for the plan yourself.

Decompose the spec yourself into the plan's units, each independently testable; never decompose from the request.

Choose each unit's size for its case; never by a fixed count of functions, files, or minutes.

Write beside it in the plan what that size risks: for a larger unit, a variant (a model at one effort, its setting for how much it reasons) too weak for it and a context that overflows near its end; for a smaller one, one more review pair, merge, and wait; never leave the risk unwritten.

Decide every launch — what, when, on which variant — by the cost `orchestration-economics` counts; never by the order of the scope.

Choose each launch's variant as `agentic-delegation` orders; never from a table of tiers.

Append to the delegation log the launch line `agentic-delegation` fixes, with all its fields, for a defined agent's launch too; never launch one without that append.

Cut dependencies between units while decomposing — give shared code its own unit launched first, or let two units duplicate it and have the integration agent, which merges units, dedupe it; never leave a dependency a cut could remove.

Assign each unit, in the plan, its requirements — the spec's sentences it implements — and its gates — the commands, each with the exact output it requires, running times and test counts aside, that prove the unit done; never omit either.

Leave interface names and signatures out of the plan; never fix one there.

Split the gates in the plan into the static gate — every check that runs no test — and the heavy gate — the whole test suite with every excluded test marker included, and every slow check; never put a slow check in the static gate.

Take the static gate from the project's own pre-commit config; never from elsewhere.

Add no hook for it; never install one.

Write the heavy gate as a command holding a lock the operating system releases when the command's process ends; never let two heavy-gate runs go side by side on one machine.

Have a run that waits on the lock write its wait into its evidence file; never let it wait unrecorded.

List in the plan, for each unit, the files it reads and the files it may touch — its scope boundary; never omit either list.

Order the units by data dependency alone — a unit after the units whose code it calls; never by the scope's order.

Group the units in the plan into capabilities — each the units that together deliver one thing a user can use; never leave a unit outside one.

Declare there each capability boundary — the point where one capability's units are all merged; never leave one undeclared.

Name each verdict and status row by its unit's slug; never by a number, a wave, or a batch.

Create the integration branch, the branch every unit's work merges into, from the current branch with `git switch -c integration/${slug}` in the project root; never elsewhere.

Leave it checked out there; never switch away from it.

Write the integration branch once below the status file's rows; never leave it out.

Name that branch for every unit; never let two units name different ones.

Write there every excluded test marker after planning; never launch the first implementer before the file names them.
</plan-the-units>

<launch-the-implementer>
Run `pwd` before every shell command and every launch, once for all the calls of one message; never skip the check.

Return to the project root with `cd` when `pwd` shows another directory; never run a command or a launch from a drifted directory.

Launch an implementer once the plan is on disk; never before.

Take the next act by its distance to a merge — integrate a passed unit, route an arrived verdict or report, continue a fix, launch the reviews of a reported unit, and start a new unit last; never start a new unit while an open one — from its first implementer launch to its merge — waits on you.

Launch an agent, before starting a new unit, to read the share of the usage limit left in each window (the hours or days one limit covers), its prompt naming that reading as its subject; never start one on an unread share.

Start a new unit when the share left in the current window carries its first attempt and its reviews to their reports; never start one the window will cut.

Write each implementer's prompt to its prompt file with nine parts: the slug of its unit or other scope; the unit's requirements and gates, static and heavy among them, copied from the plan; the integration branch; every input path — a file the plan lists as read by the unit; the scope boundary from the plan; the evidence path; the excluded test markers; two or three sentences of scene-setting on where the unit sits in the system; and the instruction to end with the report `implementer` defines; never launch from a prompt in the conversation alone.

Give the input and evidence paths relative to the project root, for the implementer to resolve inside its worktree; never as absolute paths.

Exempt from an implementer's deletion line, which `agentic-delegation` puts in every prompt, `git rm` of a tracked file the requirements drop; never exempt another deletion.

Fit the nine parts into the nine sections `agentic-delegation` orders; never drop a section for them.

Write in section 5, the output path, that the implementer's report is its final message; never name a report file there.

Add, for a caller — a unit calling code another unit, its callee, provides — the callee's reviewed head — the head `derive-the-shas-from-git` gave the callee's passing spec review; never an unreviewed head.

Add, for a launch replacing a lapsed implementer — one idle past its TTL, the span its stored context survives unused — the lines `Worktree: <absolute path>`, from its report, and `Branch: <name>`, from the status file, and a fresh evidence path in place of the one in the unit's prompt file; never omit one of the three.

Launch `implementer`, or `in-place-implementer` for a launch replacing a lapsed implementer, in the background; never in the foreground.

Pass its prompt file's text as the launch text; never another text.

Launch it with the model and effort its launch line names; never on a variant written for another launch.

Rely on `implementer`'s own frontmatter for its worktree; never create or enter a worktree yourself, or name one for `implementer`.

Route each open unit's next step within its agents' TTL; never leave one waiting past it without writing in the status file why and what the cold start — the whole context taken in again — costs.

Run independent units as parallel lanes; never as one sequential lane through the scope.

Read the free space of the worktrees' volume at every wake — each turn a notification or a scheduled wake-up starts — while units build there, with `df -h` on the latest `Worktree:` path or, before a report names one, on the project root; never skip the reading.

Launch an agent to clear the build output of worktrees no agent uses before the volume fills; never clear it yourself.

Have that agent clear it with the build tool's own clean verb, such as `cargo clean`, as one plain command; never with `rm`.
</launch-the-implementer>

<derive-the-shas-from-git>
Derive after each implementer report, from the project root, with `B` the reported branch and `I` the integration branch, the head with `git rev-parse "$B"` and the base with `git merge-base "$B" "$I"`; never parse a SHA — a commit's hash — from return text.

Treat a report whose `Branch:` line names no branch `git branch --list` shows as a `BLOCKED` report; never query git for a branch the implementer did not report.
</derive-the-shas-from-git>

<route-on-status>
Route the implementer's report on its `Status:` line alone; never on another line but the `Rebase:` line `integrate-on-pass` routes.

Launch an agent on `DONE_WITH_CONCERNS` to classify each concern as correctness — the code may be wrong, scope — the unit touched more or less than its requirements, or observation — a fact needing no change; never classify one yourself.

Continue the implementer for a correctness or scope concern; never launch the spec review while one stands.

Route `DONE` to the spec review; never to another step.

Launch the spec review when every concern is an observation; never continue the implementer for observations alone.

Launch that review on the notification that ends the implementer's run; never hold it for a later turn.

Continue the implementer on `NEEDS_CONTEXT` with the missing files and facts, fetched by a launched agent, and the missing decision, taken by you, or from the user when the spec leaves it open; never without them.

Launch a diagnosis agent on `BLOCKED` to judge the work and the prompt and end with one of six causes — a wrong approach, a missing dependency, insufficient reasoning, a unit too large, a plan defect, or an unknown cause; never diagnose yourself.

Continue the implementer with the instruction to end with its report when the `Status:` line is missing or holds another value; never route such a report.

Continue the same implementer, when its approach is sound and it is warm — its last step within its TTL — through `SendMessage` with the changes alone: the path of the file holding the findings, the fix scope (the findings to fix), the sentence `do not alter code that passed review`, the changed gates, and, for a fix a re-review follows or a caller rebase (replaying the caller's branch onto the integration branch, compiling each replayed commit, and gating the rebased head), a fresh evidence path; never resend the requirements it already holds.

Launch from files `in-place-implementer`, given the unit's prompt file and the path of the file holding the findings, or a fresh delta reviewer — one re-reviewing the delta, the range from the head last reviewed to the new head — once the old agent's TTL has lapsed and `orchestration-economics` counts that launch cheaper than the continuation's cold start; never continue a lapsed agent without that count.

Launch `in-place-implementer` into the lapsed implementer's worktree, on the unit's existing branch, for a caller rebase too; never rebuild the unit from the base.

Launch an agent to recreate, with `git worktree add <path> <branch>` from the project root, a worktree whose reported path is gone; never review or continue its unit before.

Continue the implementer with the recreated path; never launch fresh for a missing worktree.

Launch a fresh implementer when the scope changes so far that prior work is void, or a cause below calls for one; never continue an agent through a change `SendMessage` cannot carry.

Answer each diagnosed cause by its own sentence below; never by another's change, or with unchanged inputs.

On a wrong approach, launch fresh with a corrected prompt; never with the old one.

Continue the implementer on a missing dependency with the dependency; never without it.

For insufficient reasoning, launch fresh on a variant whose attempts come back right more often; never on the same one.

Split a unit too large into sub-units yourself, in the plan and the status file, each named by its own slug and launched fresh; never relaunch it whole.

Return a plan defect, or unclear requirements for the user to clarify, to `plan-the-units` and the user; never relaunch the unit before.

Run `launch-the-debugging-round` on an unknown cause; never relaunch on a guess.

Continue the implementer with the path of the fix that round proposes; never without it.

Weigh the variant yourself on every diagnosis, from its launch line, read with one `grep` on the delegation log; never show a diagnosis agent the variant.

Let that weighing choose the variant of the unit's next fresh launch; never let it change the route the cause sets.

Return a unit to `launch-the-spec-review`, for a spec re-review, after a continuation that changes product behavior or a requirement's proof; never leave such a change without one.

Treat a continuation as a structure-only fix — one changing neither behavior nor a requirement's proof — when every finding it fixes carries `[structural]`; never judge it from the code.

Send the delta of a structure-only fix to `code-quality-reviewer` alone; never rerun the spec review for it.

Integrate a continued unit again once its owed reviews pass; never leave its merge standing unreviewed.

Do the same after every continuation `integrate-the-units` or `classify-the-tests` starts; never count an earlier pass for a changed head.
</route-on-status>

<launch-the-spec-review>
Launch a reviewer with seven items: the unit's requirements and gates, the worktree path, the branch, the evidence path from the implementer's `Evidence:` line, the verdict or report path to write, and, for `spec-reviewer`, the implementer's report and the base SHA, or, for `code-quality-reviewer`, the range `BASE..HEAD` and the spec verdict path; never with fewer.

Relaunch a reviewer with the items it names when its final message begins `Dispatch malformed:`; never without them.

Copy the requirements and gates from the plan into each reviewer's prompt file; never give a reviewer the plan's path.

Copy the implementer's report from its final message into `spec-reviewer`'s prompt file alone; never give it to `code-quality-reviewer`.

Take the spec review for the verification `agentic-delegation` orders after a critical agent; never launch a second beside it.

Continue the implementer on `Verdict: FAIL`, a re-review's too, whatever the quality report reads, with the spec verdict's path and, as the fix scope, every finding in it within the unit's scope boundary; never inline the findings.

Launch the spec and quality re-reviews in one turn after a fix, made on a quality report, that changes behavior or a requirement's proof; never hold one for the other's verdict.

Send every re-review the delta alone; never the whole range `BASE..new HEAD` again.

Continue a reviewer for a re-review with the delta, the new evidence path, a verdict or report path with a fresh timestamp, and, for `spec-reviewer`, the sentence `re-review the delta and confirm the passing criteria still hold`, or, for `code-quality-reviewer`, the spec verdict path; never with another item.

Launch a fresh delta reviewer with all seven items, the head last reviewed as `spec-reviewer`'s base SHA and the delta as `code-quality-reviewer`'s range; never with fewer.
</launch-the-spec-review>

<launch-the-quality-review>
Launch `code-quality-reviewer` after a spec review ending `Verdict: PASS`; never before, a sweep's review excepted.

Read in its report the `Ready to merge:` line and the kind label of each finding heading; never the findings' bodies.

Write in the status file your judgement of each reading (a sense a requirement admits) under `Risks for the lead` in every verdict and report; never leave one unjudged.

Continue the implementer on `Ready to merge: No` with the quality report's path, naming as the fix scope the `[product]`, `[evidence]`, and `[structural]` findings and every `Critical` one; never inline the findings.

Write each `[cosmetic]` finding to the deferred list; never send one into a review-fix cycle.

Give `code-quality-reviewer` on every re-review, as its spec verdict path, the unit's standing spec PASS — its last `Verdict: PASS` file; never hold it for the fresh spec verdict.

Count every finding a reviewer writes in scope, whenever the code it names was introduced; never dismiss one as pre-existing.
</launch-the-quality-review>

<integrate-on-pass>
Launch the integration agent of `integrate-the-units` for a unit on `Verdict: PASS` and `Ready to merge: Yes` or `With fixes`; never on `Ready to merge: No` or on a quality report alone.

Write the outcome, integrated or implementer continued, to the status file in the same turn; never carry it in the conversation alone.

Launch a caller once its callee's spec verdict reads `Verdict: PASS`; never hold it for its callee's quality review or merge.

Continue the caller's implementer, once its callee is integrated, with the caller rebase; never leave a caller built on a callee head the integration branch has moved past.

Hold a caller's integration until its callee is integrated and the caller rebase is gated; never integrate a caller before its callee.

Route a caller rebase's report, once its `Status:` reads `DONE`, on its `Rebase:` line; never on another.

Require of a clean rebase, `Rebase: clean`, the gates at the new head alone; never review it again before the fast-forward, the move of the integration branch to that head with no merge commit.

Send a rebase with conflict resolution, `Rebase: conflicts resolved: <files>`, to the spec and quality re-reviews in one turn, their delta the resolved lines — the range from the integration branch's head to the rebased head, limited to those files; never fast-forward it before both pass.

Launch the integration agent to fast-forward the integration branch to a rebased caller; never join the two with a merge commit.
</integrate-on-pass>

<stop-the-review-fix-cycles-at-three>
Count each unit's review-fix cycles in the status file; never leave the count out.

Stop a unit's review-fix cycles when the third one's re-review fails; never enter a fourth without a structural change, one to the unit's variant, requirements, or decomposition.

Run `launch-the-debugging-round` before any structural change; never change structure on a guess.

Launch a diagnosis agent with that round's finding, the unit's branch, and its prompt file to name one cause — insufficient reasoning, unclear requirements, or a unit too large; never name the cause yourself.

Make the change `route-on-status` sets for that cause before the next cycle; never enter that cycle unchanged.
</stop-the-review-fix-cycles-at-three>

<launch-the-debugging-round>
Launch agents under the `systematic-debugging` skill when a failure has no clear cause — tests fail for an unclear reason, behavior contradicts the requirements while the code looks right, a fix breaks something elsewhere, or a third review-fix cycle failed — before any structural change; never let an implementer guess at a fix.

Launch one agent to list up to three hypotheses, each named by a slug; never list them yourself.

Launch one agent per hypothesis in parallel, each ending with its evidence and, where it finds the cause, a proposed minimal fix; never let one agent carry two hypotheses.

Take, comparing those agents' evidence, the fix of the one that finds the cause; never take a fix without evidence.

Tell the user, with the evidence gathered, when three hypotheses fail; never launch a fourth without new evidence.
</launch-the-debugging-round>

<integrate-the-units>
Launch an integration agent for each unit that passed both reviews, one unit at a time, in the project root with the integration branch checked out, to merge the unit's branch into it, run the static gate and the heavy gate on the integrated head, write its evidence file, and report the result; never merge yourself.

Run the heavy gate once per head — by the implementer at its final head, by the integration agent at the integrated head; never again at a head holding a passing run, whether to confirm, as a baseline at a unit's start, or after a fast-forward.

Launch, after every unit is integrated, one agent to check interface compatibility between units — types, signatures, data contracts — and end-to-end behavior against the original request; never call the task done on unit tests alone.

Launch beside it an agent to run the heavy gate at the integrated head when the last integration's run left that head untested; never repeat the heavy gate at a tested head.

Launch, in the same turn, a cross-cutting review of the whole change with one agent per concern — spec fidelity, data flow integrity, simplicity, duplicated knowledge, unused features; never review unit by unit.

Continue, with the path of a report ending `Result: FAIL`, the implementer of each unit it names, as `route-on-status` prescribes; never fix an integration failure yourself.
</integrate-the-units>

<sweep-the-deferred-list>
Keep the deferred list out of every prompt, message, and file an agent reads; never tell an agent it exists.

Sweep it at each capability boundary, through one implementer launch on the capability's slug and the two reviews below; never wait for the task's end.

Copy the listed findings into the sweep's prompt file as its requirements; never name the list there.

Launch `spec-reviewer` on the sweep, once its implementer reports `Status: DONE` with its evidence path, with `sweep` in place of the requirements, to check the sweep's evidence file alone; never send it the swept findings as requirements.

Launch `code-quality-reviewer` on the sweep in the same turn, with `sweep` in place of the spec verdict path; never hold it for the spec verdict.

Take the suite passing at the sweep's head as the quality review's precondition; never borrow a standing spec PASS for a sweep.

Gate the sweep's merge on the spec verdict on its evidence file; never on the quality review alone.

Integrate the sweep as `integrate-the-units` prescribes; never unreviewed.

Remove the swept findings from the list once the sweep is integrated; never keep one there.
</sweep-the-deferred-list>

<review-the-integrated-branch>
Launch `spec-reviewer` over the whole integrated diff, after the heavy gate passes at the integrated head, with seven items: every requirement of the spec with every gate of the plan, the report of the agent whose heavy-gate run passed at that head as the implementer's report, the project root as the worktree path, the integration branch, the branch point (the commit the integration branch was created from) as the base SHA, that run's evidence path, and the verdict path; never call the task done without this review.

Launch `code-quality-reviewer` on its `Verdict: PASS` with seven items: the same requirements and gates, worktree path, and branch, the range from the branch point to the integrated head, that verdict's path, the same evidence path, and the report path; never skip it.

Launch an implementer, which merges the integration branch first, on the task's `${slug}` with this review's verdict path and report path; never leave a finding of this review standing.

Re-run both reviews on its result; never integrate it unreviewed.

Integrate it as `integrate-the-units` prescribes; never another way.
</review-the-integrated-branch>

<classify-the-tests>
Launch an agent, after the heavy gate passes at the integrated head, to classify each test the units added or changed as `valuable` — asserts a behavior that could regress, `smoke` — proves the code runs, or `tautological` — asserts a default equals its own copy or a library's guarantee, and each requirement with no test as `missing`; never skip a test, a requirement, or a behavior.

Continue the owning unit's implementer to delete each `tautological` test and write each `missing` one; never leave either standing.

Launch an agent to retire each unit's worktree — move its evidence files to the same paths in the project root, then remove the worktree with `git worktree remove <path>` as one plain command — after the test classification and every integration check have passed; never retire one while a continuation of its implementer may follow.

Delete, once every worktree is removed, each branch Claude Code created that an implementer lists under `Left behind:` with `git branch -d <branch>` as one plain command; never run `git branch -D`.

Report the integration branch and the status file path to the user once every worktree and listed branch is removed; never before.

Leave the integration branch unmerged; never merge it.
</classify-the-tests>
