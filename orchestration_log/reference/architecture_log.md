# Architecture Log

**What this is.** How this marketplace's core mechanics changed over time to become what they are now.
Append-only, flat, oldest first. Every entry is a dated past-tense statement about one change, which is
why append-only is correct here where it is wrong for a living document: a claim about what happened on
a date cannot go stale.

**What it is not.** `capabilities.md` describes the system as it is NOW and has no past tense — go there
for current shape. `ground-truth.md` holds the problem frame, which does not change. `conventions.md`
holds what a reader must DO, each rule stating its own why. Git holds every change, including the ones
that shaped nothing.

**Admission, both halves required.** An entry needs a FROM — a shape the system actually HELD, not a
plan that was abandoned — and it must have changed what is COMPUTED or what is RUNNABLE. `runnable`
means the boundary between impossible and possible moved for a skill, a hook, or a dispatch: a silent
failure mode closed, a dependency removed, a file a live protocol reads or writes relocated. `computed`
means the shape of an artifact or record changed. Tooling, CLI surface, documentation, process, style
preference, and review outcomes never qualify, however much work they represent.

**The core is five things:** how a skill is structured and loaded; how a hook fires and what it may
inject; how an agent is dispatched and supervised; how session memory and continuity are modeled; how a
plugin's skills and agents are bounded and grouped.

**`INVALIDATES` is the field to read before relying on an older design.** A path, a hook step, or a
prompt pattern named there no longer holds once its entry lands.

Assembled 2026-09-18 from `orchestration_log/reference/decisions.md`, which held 90 entries of mixed
content — architecture changes beside style rulings, process calls, and governance decisions already
stated with their own rationale in `ETHOS.md`, `CLAUDE.md`, and `conventions.md` — and was replaced by
this file. 24 changes survived the admission test.

**Resolving an `EVIDENCE` line.** Lines cite `decisions.md`'s dated section headers, which no longer exist
in the working tree. The file is retrievable in full at commit `a6ba4a7f929ef08849484999aaa3d7516670bb35`,
the last commit in which it existed:
`git show a6ba4a7f929ef08849484999aaa3d7516670bb35:orchestration_log/reference/decisions.md`.

---

## 2026-04-13 — References eliminated marketplace-wide; every skill becomes self-contained
KIND:          runnable
FROM → TO:     skills citing external files by `@`-reference, trusted to be read at runtime → every
               skill inlines its own content; references eliminated marketplace-wide
WHY:           models do not follow `@`-references in practice, so referenced content never executes
INVALIDATES:   any skill design relying on cross-file `@`-reference resolution at runtime
EVIDENCE:      decisions.md 2026-04-13

## 2026-04-13 — Skills are scoped to file artifacts; no platform API calls
KIND:          runnable
FROM → TO:     a skill free to call an external platform API → a skill produces only file artifacts on
               disk; publishing is left to the user
WHY:           platform coupling ties a skill's behavior to one ecosystem's API surface and removes the
               user's choice of where output goes
INVALIDATES:   nothing shipped; forecloses platform-calling skill designs going forward
EVIDENCE:      decisions.md 2026-04-13

## 2026-04-16 — `dev-orchestration` merges into `dev-discipline`, beside its agents
KIND:          runnable
FROM → TO:     the skill and the agents it launches split across two plugins, requiring cross-plugin
               dispatch → both live in one plugin
WHY:           a skill and the agents it launches belong together; cross-plugin dispatch created
               maintenance friction
INVALIDATES:   any dispatch path assuming the skill's prior plugin location
EVIDENCE:      decisions.md 2026-04-16 (breaking change, commit `e417a6f`)

## 2026-04-16 — Prompt hooks rejected permanently; `command` is the only hook type
KIND:          runnable
FROM → TO:     hooks authored as either `prompt` or `command` type → `command`-type only,
               marketplace-wide
WHY:           prompt hooks fail silently on `Stop` and `PreToolUse`, the two blocking events that
               matter, and carry no ecosystem adoption
INVALIDATES:   any hook design relying on the `prompt` type on `Stop` or `PreToolUse`
EVIDENCE:      decisions.md 2026-04-16

## 2026-04-16 — Hooks gate on configuration existence and stay silent when unconfigured
KIND:          runnable
FROM → TO:     a hook fires unconditionally regardless of project setup → a hook checks for its config
               directory or file first and stays silent when absent
WHY:           an ARRIVE hook injecting mandatory reads means nothing to a project carrying no
               `orchestration_log/reference/`
INVALIDATES:   nothing measured; removes false-positive hook firing on an unconfigured project
EVIDENCE:      decisions.md 2026-04-16

## 2026-04-17 — Corpora above roughly 500KB synthesize via map-reduce scouts, not single-context read
KIND:          computed
FROM → TO:     one context ingesting a whole corpus for synthesis → per-section sonnet scouts feeding
               one opus assembler once a corpus crosses roughly 500KB
WHY:           single-context synthesis over 600K+ tokens measurably degrades
INVALIDATES:   any synthesis attempted in one context above the threshold
EVIDENCE:      decisions.md 2026-04-17

## 2026-04-29 — Hook mandates inject exactly one unconditional command
KIND:          runnable
FROM → TO:     a hook mandate could branch conditionally, letting the orchestrator decline to parse a
               branch → exactly one unconditional command per mandate; branching moves to the receiving
               agent
WHY:           a conditional mandate becomes an escape hatch the orchestrator can decline
INVALIDATES:   any hook mandate authored with conditional branches
EVIDENCE:      decisions.md 2026-04-29

## 2026-04-30 — The orchestrator delegates every file operation
KIND:          runnable
FROM → TO:     the orchestrator free to edit files directly → every file operation delegated to a
               subagent
WHY:           the orchestrator's context is the scarce resource; direct edits collapse the separation
               the role exists to hold
INVALIDATES:   nothing shipped
EVIDENCE:      decisions.md 2026-04-30
SUPERSEDED-BY: 2026-08-08 — narrowed by the session-memory exception

## 2026-05-06 — Delegation loses both escape hatches; prompts never inline file content
KIND:          runnable
FROM → TO:     two carve-outs existed in the delegation rule, and a prompt could inline file content
               directly, skill files included → both carve-outs deleted; every prompt cites a path and
               line range instead
WHY:           owner ruling: "nothing is small enough to be done by the orchestrator"; "skill files have
               physical paths on disk"
INVALIDATES:   any prompt authored with inlined file content or a standing orchestrator carve-out
EVIDENCE:      decisions.md 2026-05-06

## 2026-05-06 — Every agent launch runs in the background
KIND:          runnable
FROM → TO:     an agent launch could block the orchestrator in the foreground → every launch is
               backgrounded
WHY:           a blocked orchestrator cannot answer the notification it is waiting for
INVALIDATES:   any dispatch pattern relying on a foreground, blocking launch
EVIDENCE:      decisions.md 2026-05-06

## 2026-06-17 — Hooks inject `SKILL.md` at runtime instead of duplicating protocol text
KIND:          runnable
FROM → TO:     protocol text duplicated inline inside hook templates → hooks inject the skill file
               itself at runtime
WHY:           duplicated protocol drifts from its source; runtime injection propagates a skill edit
               with no second edit
INVALIDATES:   any hook template carrying its own copy of protocol text
EVIDENCE:      decisions.md 2026-06-17

## 2026-06-19 — No inline-principles binding path: a name is not a source
KIND:          runnable
FROM → TO:     a binding could proceed from a principle set's name alone → binding requires loading the
               actual source content; naming without loading is refused
WHY:           binding to content reconstructed from a name is confabulation
INVALIDATES:   any binding performed from a name with no source load
EVIDENCE:      decisions.md 2026-06-19

## 2026-06-24 — Skill files adopt XML structure and Claude Code's native vocabulary
KIND:          computed
FROM → TO:     skills structured as markdown-header prose → XML-tagged sections using the platform's
               native terms
WHY:           XML tags are hard scope delimiters where markdown headers are soft hints, and native
               terms are recognized faster than invented ones
INVALIDATES:   nothing shipped; supersedes markdown-header skill authoring going forward
EVIDENCE:      decisions.md 2026-06-24

## 2026-06-24 — Safety-net crons fire at roughly 1.2N minutes for an N-minute operation
KIND:          runnable
FROM → TO:     no standing rule for safety-net cron timing → crons set to fire at roughly 1.2x the
               expected operation duration
WHY:           firing just after the expected window catches a real failure; firing mid-flight only
               reports "still running"
INVALIDATES:   nothing shipped
EVIDENCE:      decisions.md 2026-06-24

## 2026-06-24 — `SendMessage` continuation becomes the happy path for follow-up work
KIND:          runnable
FROM → TO:     follow-up work re-launched a fresh agent, discarding the files and reasoning it already
               held → `SendMessage` continuation is the default
WHY:           a fresh launch pays 3-5k reinitialization tokens and discards held context, per a
               downstream field report
INVALIDATES:   any follow-up dispatch pattern defaulting to a fresh launch
EVIDENCE:      decisions.md 2026-06-24

## 2026-08-08 — Five-file memory ontology adopted; Status Snapshot retired as a category
KIND:          computed
FROM → TO:     memory held under a partial ontology including a Status Snapshot category →
               `ground-truth.md`, `capabilities.md`, `conventions.md`, `user_deferred_items.md`,
               `decisions.md`; Status Snapshot retired
WHY:           downstream field observation confirmed the ontology in production use while the process
               half existed only on paper
INVALIDATES:   any memory read/write path assuming a Status Snapshot category
EVIDENCE:      decisions.md 2026-08-08
SUPERSEDED-BY: 2026-09-15 in part — the concerns this ontology carried begin dissolving into `memento`;
               2026-09-18 in part — `decisions.md` itself is retired, replaced by this file

## 2026-08-08 — Session memory becomes the sole exception to full delegation
KIND:          runnable
FROM → TO:     the 2026-04-30 delegation rule held with no exception → the orchestrator writes the five
               living files, `failures.md`, and `session.md` directly; every other file stays delegated
WHY:           narrows the delegation rule to a named path list rather than leaving it absolute
INVALIDATES:   any reading of the 2026-04-30 entry as still absolute
EVIDENCE:      decisions.md 2026-08-08

## 2026-08-08 — `SubagentStart` hooks inject element names, purposes, and protocol, never content
KIND:          runnable
FROM → TO:     unstated injection scope for `SubagentStart` → the hook injects names, purposes, and
               protocol only; content itself is never injected at this hook
WHY:           codified as a platform fact rather than repaired as a defect
INVALIDATES:   any `SubagentStart` hook design injecting full content
EVIDENCE:      decisions.md 2026-08-08

## 2026-08-08 — `session-state.md` collapsed; `session.md` written at will
KIND:          runnable
FROM → TO:     a separate scratch continuity file (`session-state.md`) alongside `session.md` →
               `session-state.md` retired; the orchestrator writes `session.md` directly at will, a
               seventh direct-write exception beside the five living files and `failures.md`
WHY:           one session, one continuity surface
INVALIDATES:   any read or write path targeting `session-state.md`
EVIDENCE:      decisions.md 2026-08-08

## 2026-09-15 — `TaskOutput` deprecated for local-agent progress checks
KIND:          runnable
FROM → TO:     `TaskOutput` used to check a local agent's progress → deprecated for that task type, no
               non-flooding replacement identified
WHY:           `TaskOutput` returns the full subagent transcript and floods orchestrator context
               permanently
INVALIDATES:   any progress-check path calling `TaskOutput` on a local agent
EVIDENCE:      decisions.md 2026-09-15

## 2026-09-15 — Five memory and session concerns leave the orchestration plugin for a ground-up rebuild
KIND:          runnable
FROM → TO:     discontinuous existence, artifact management, orientation, record keeping, and session
               management held (partially, textually fused) inside the orchestration plugin → all five
               dissolve out of orchestration and are rebuilt as a separate system (`memento`),
               ontology-first
WHY:           only artifact management, record keeping, and half of session management were textually
               fused, in one sentence, with no machine-readable schema for any Artifact Contract table
INVALIDATES:   any assumption that orchestration owns these five concerns going forward
EVIDENCE:      decisions.md 2026-09-15

## 2026-09-18 — `envsubst` and PyYAML dependencies removed; every plugin runs on stdlib only
KIND:          runnable
FROM → TO:     hooks across manifesto, orchestration, and dev-discipline called `envsubst` and imported
               PyYAML, both unverified third-party dependencies → `envsubst` replaced by
               `render_template()` (python3 stdlib `re.sub`), PyYAML replaced by `mini_yaml.py` (a
               block-style subset parser); every plugin now depends on nothing beyond bash, git, and
               stock python3
WHY:           a fresh sandbox crashed every manifesto hook and the orchestration ARRIVE hook; the YAML
               failure was masked by `2>/dev/null` under `set -euo pipefail`, turning a plain
               `ModuleNotFoundError` into an opaque hook error
INVALIDATES:   the general hooks reference's prior `envsubst` prescription as the template-output
               pattern
EVIDENCE:      decisions.md 2026-09-18

## 2026-09-18 — The manifesto clone moves from `/tmp` to the project, and `ensure_repo` finally runs
KIND:          runnable
FROM → TO:     `ensure_repo()` existed since the manifesto plugin's first version but was never called
               from any hook; every environment relied on a hand-cloned `/tmp/claude-manifesto-repo` →
               wired into `SessionStart` and `PostCompact`; clone target moves to
               `<project_dir>/.claude/manifesto-repo/LLM_MANIFESTOS`, project-local, with a
               self-ignoring `.gitignore`
WHY:           no hook had ever invoked `ensure_repo()`, so every fresh sandbox depended on a manual
               clone step no automation performed
INVALIDATES:   every doc reference to the old `/tmp/claude-manifesto-repo` path
EVIDENCE:      decisions.md 2026-09-18

## 2026-09-18 — `decisions.md` retired; this file becomes the core-change record
KIND:          runnable
FROM → TO:     every ruling logged to one append-only `decisions.md` ledger, read and written every
               session by the ARRIVE hook and the orchestration skills → core-shape changes recorded
               here alone; every other ruling is written directly into the file its rule, fact, or
               intention belongs to, in the turn it is made
WHY:           mirrors the restructuring already proven in `embedding_finetuning_for_ecommerce`;
               `decisions.md`'s mixed content — style, process, and governance calls already stated
               with their own rationale in `ETHOS.md`, `CLAUDE.md`, and `conventions.md` — added no
               signal this file's narrower admission test needed
INVALIDATES:   the ARRIVE hook's `decisions.md` tail-read step; `agentic-delegation`, `session-close`,
               and `session-checkpoint`'s `decisions.md` wiring (updated in the same change)
EVIDENCE:      `git show a6ba4a7f929ef08849484999aaa3d7516670bb35:orchestration_log/reference/decisions.md`

## 2026-09-18 — Session/artifact continuity leaves orchestration and dev-discipline; discontinuous-existence coping stays
KIND:          runnable
FROM → TO:     `agentic-delegation` owned the ARRIVE/WORK/LEAVE frame, the five-living-file contract,
               and a session-memory delegation exception; `session-checkpoint` and `session-close`
               ran the checkpoint and LEAVE protocols; the ARRIVE hook injected a five-file read
               order → all of it retired. `session-checkpoint` and `session-close` become thin
               pointers to `memento:event-capture` and `memento:span-closure`. The ARRIVE hook
               (renamed `session-start.sh`, template renamed `orientation-reminder.txt`) points at
               `memento:init` instead of injecting a read order, and gates on `CLAUDE.md` existing
               rather than `orchestration_log/reference/`. `agentic-delegation`'s
               `<launch_and_monitor>` block — liveness checks, safety-net crons, mid-flight
               correction, the discontinuous-existence framing — is untouched: it copes with a
               dispatch dying mid-flight, not with memory continuity across sessions, and stays at
               the orchestration level
WHY:           `memento` now owns record continuity end to end; duplicating that ownership in
               orchestration and dev-discipline produces two systems that can disagree
INVALIDATES:   any reference to `agentic-delegation`'s five-living-file contract, the session-memory
               delegation exception, or the ARRIVE/WORK/LEAVE frame; `session-close`'s LEAVE
               protocol steps L0-L6 and its `extract_metrics.py` script (removed, orphaned by the
               same change); `dev-orchestration`'s "audit test markers during ARRIVE" wording
EVIDENCE:      this migration

## 2026-09-18 — The orientation-reminder hooks move from orchestration to memento
KIND:          runnable
FROM → TO:     `session-start.sh` and `templates/orientation-reminder.txt` shipped inside
               `orchestration/hooks/`, a plugin that no longer owns memory or continuity → both move
               into `memento/hooks/`, alongside the `memento:init` entry point they point at
WHY:           a plugin's hooks belong with the plugin whose domain they serve; orchestration had
               already lost that domain to memento
INVALIDATES:   `orchestration/hooks/` as a path (directory removed); orchestration's own SessionStart
               and PostCompact hook registration
EVIDENCE:      this migration

## 2026-09-18 — The PostCompact hook is dropped; SessionStart absorbs its matcher
KIND:          runnable
FROM → TO:     two hooks, SessionStart (`startup|resume`) and PostCompact (`*`), both emitting plain
               stdout → one SessionStart hook, matcher `startup|resume|compact`, PostCompact removed
WHY:           PostCompact's `hookSpecificOutput.additionalContext` fails schema validation outright
               — "Invalid input"; the schema accepts only `PreToolUse`, `UserPromptSubmit`,
               `PostToolUse` — and PostCompact has no plain-stdout channel either, confirmed via
               github.com/anthropics/claude-code/issues/46191 (closed not-planned). SessionStart's
               `compact` matcher has a parallel, separately-reproduced bug for the JSON form
               (issues/28305, closed not-planned); plain stdout, already in use, is undocumented for
               `compact` specifically but carries no matcher carve-out in the docs and is the only
               channel left
INVALIDATES:   the "SessionStart and PostCompact hooks inject context" design pattern this repo's
               own `hooks-reference.md` recommended; any hook config pairing SessionStart with a
               PostCompact hook for context injection
EVIDENCE:      this migration; github.com/anthropics/claude-code/issues/46191, github.com/anthropics/claude-code/issues/28305

## 2026-09-27 — Discontinuous existence leaves orchestration for agent-conduct:check-back
KIND:          runnable
FROM → TO:     `agentic-delegation` carried `<understand_discontinuous_existence>`, `<ensure_liveness>`,
               and `<manage_long_processes>` — liveness framed as supervising dispatched agents, with
               safety-net crons and size checks → the material becomes `agent-conduct:check-back`,
               whose subject is the agent itself: before ending a turn that leaves anything pending,
               arrange the next wake; on waking, look. It carries no policy for managing other
               agents. `agentic-delegation` keeps one `<check_back_on_pending_work>` tag naming it and
               a rule that every launch prompt lives in a file. A Stop hook reads the documented
               `background_tasks` and `session_crons` inputs and continues the turn when work is
               pending with no wake set; a resume-only SessionStart hook names what the old session
               left running
WHY:           owner ruling — continuing to exist is about the agent, not about agents; every agent
               under orchestration handled slow helpers by judgement
INVALIDATES:   the three removed `agentic-delegation` tags; `TaskOutput` progress checks (deprecated);
               "agents cannot launch other agents" (subagents nest three deep)
EVIDENCE:      https://code.claude.com/docs/en/hooks.md#stop-input

## 2026-09-27 — Plugins declare dependencies on each other
KIND:          runnable
FROM → TO:     no plugin declared a dependency; a skill naming another plugin's skill failed silently
               when that plugin was absent → `plugin.json` `dependencies`: orchestration → memento,
               agent-conduct; dev-discipline → orchestration; qa-automation → orchestration. A missing
               or disabled dependency disables the dependent
WHY:           owner ruling, once the platform supported it
INVALIDATES:   installing orchestration, dev-discipline, or qa-automation alone
EVIDENCE:      https://code.claude.com/docs/en/plugins/dependencies.md

## 2026-09-27 — orchestration is untied from memento
KIND:          runnable
FROM → TO:     orchestration declared a dependency on memento and named its skills in
               `agentic-delegation`, `research-tree`, `MAINTAINERS.md`, and two retired stubs,
               `session-close` and `session-checkpoint`, whose only content redirected to memento →
               every mention removed, both stubs deleted, `dependencies` reduced to `["agent-conduct"]`.
               orchestration installs and runs without memento
WHY:           owner ruling — the dependency was never intended; it came from references left by the
               2026-09-18 continuity migration
INVALIDATES:   `orchestration:session-close`, `orchestration:session-checkpoint`; the orchestration →
               memento edge in the 2026-09-27 dependency entry
EVIDENCE:      this change

## 2026-10-05 — dev-discipline's review-chain mandates move from SubagentStop injection to recorded state and a Stop hook
KIND:          runnable
FROM → TO:     three `SubagentStop` scripts, one per review-chain agent, each printing a mandate as
               `hookSpecificOutput.additionalContext` → one script, `hooks/review-chain.py`, behind
               three anchored `SubagentStop` matchers that record a pending stage, a `PostToolUse` hook
               on `Agent` that retires the stage the launched agent satisfies and injects for a
               foreground completion, and a main-session `Stop` hook that continues the orchestrator's
               turn with the pending stage's mandate, three times at most, once for a merge decision
WHY:           hooks.md states that SubagentStop output keeps the subagent running and names
               `PostToolUse` on `Agent` as the parent-injection path, so every mandate the old scripts
               printed landed in the implementer or reviewer and never in the orchestrator; the plugin
               agent type is the plugin-scoped `dev-discipline:implementer`, which the bare matchers
               matched by substring alone
INVALIDATES:   `hooks/implementer-stop.sh`, `hooks/spec-reviewer-stop.sh`,
               `hooks/code-quality-reviewer-stop.sh`; the "Agent Lifecycle Chain" pattern in
               `hooks-reference.md` that recommends `additionalContext` from SubagentStop to drive the
               parent; the bare `implementer` matcher form for plugin agents
EVIDENCE:      https://code.claude.com/docs/en/hooks.md#subagentstop; this change

## 2026-10-05 — The implementer preloads `tdd` and merges the integration branch; path re-rooting leaves the agents
KIND:          runnable
FROM → TO:     the implementer, spec-reviewer, and code-quality-reviewer each carried a path re-rooting
               protocol against absolute paths escaping the worktree, and the implementer built from the
               worktree's starting commit → the implementer declares `skills: [dev-discipline:tdd]`, so
               the full procedure is in its context at start, and runs `git merge <integration-branch>`
               first; no agent re-roots paths; the reviewers read the worktree by absolute path with
               `git -C`
WHY:           Claude Code ≥2.1.203 refuses edits and commands resolving to the main checkout from an
               isolated subagent, closing the hazard the protocol guarded; subagent worktrees branch from
               the default branch, so a unit built on unmerged work needs the merge
INVALIDATES:   the "Absolute paths in a dispatch prompt defeat `isolation: worktree` silently" row of
               `capabilities.md`; any brief that passes main-checkout absolute paths expecting re-rooting
EVIDENCE:      https://code.claude.com/docs/en/worktrees.md#how-claude-code-enforces-isolation; https://code.claude.com/docs/en/sub-agents.md#preload-skills-into-subagents

## 2026-10-06 — The review chain gates on `Status: DONE` and recognizes `SendMessage` continuations
KIND:          runnable
FROM → TO:     every implementer stop opened a spec-review stage, and only an `Agent` launch retired a
               stage → an implementer stop opens the stage on `Status: DONE` alone; the script keeps an
               agent-id → kind map from stops and launches, and `PostToolUse` on `SendMessage` to a
               known id retires the stage that agent satisfies; the mandates say "send to the reviewer —
               a launch for a first review, a continuation for a re-review"
WHY:           `dev-orchestration` routes `NEEDS_CONTEXT` and `BLOCKED` away from review and continues
               the same reviewer for re-reviews through `SendMessage`, so the old chain nagged for a
               launch the skill forbids and demanded review of a blocked unit (seam check 2026-10-06)
INVALIDATES:   the `^Agent$` matcher form; the "launch now" wording of the three mandate templates;
               the list-shaped state file
EVIDENCE:      `orchestration_log/recon/2026-10-06/checks/seam-hooks.md`; this change

## 2026-10-06 — dev-discipline splits into dev-discipline 3.0.0, dev-cycle 1.0.0, and dev-cycle-lite 1.0.0
KIND:          runnable
FROM → TO:     one plugin, dev-discipline 2.2.0, holding seven skills, three agents, and the review-chain hooks; `dev-orchestration` launched a `defensive-planning` agent to plan units; no spec stage → dev-discipline keeps the five agent-agnostic skills and nothing else; dev-cycle holds the loop skill (`specify → plan → implement → review → integrate`, the orchestrator planning units itself), `spec-capturer`, the three moved agents, and the hooks under the `dev-cycle:` prefix; dev-cycle-lite holds `prescriptive-planning` (the moved `defensive-planning`, now fixing every signature), `lite-cycle`, `prescriber` (opus), `suborchestrator` (sonnet), `executor` (haiku); every move is a git rename
WHY:           the owner's PR #2 review: planning the orchestration is the orchestrator's work, the
               agentic implementer and the prescription-following executor are different dynamics, and
               the loop needs an owner-interviewing spec stage
INVALIDATES:   `dev-discipline:dev-orchestration`, `dev-discipline:defensive-planning`, the
               `dev-discipline:*` agent names and hook matchers; the `orchestration` dependency of
               dev-discipline; the `skills: [dev-discipline:tdd]` preload of the moved agents
EVIDENCE:      `orchestration_log/history/2026-10-06/reviews/dev-cycle-restructure-plan.md`; PR #3; this change

## 2026-10-06 — dev-cycle agents load `dev-discipline:tdd` through the `Skill` tool, not `skills:`
KIND:          runnable
FROM → TO:     `implementer` and `code-quality-reviewer` declared `skills: [dev-discipline:tdd]`, with the `Skill` invoke as a fallback when the text was absent → no `skills:` block; both agents invoke the skill with the `Skill` tool as their first step
WHY:           headless probes (`claude -p --plugin-dir`, sonnet, 2026-10-06): a same-plugin preload lands,
               a cross-plugin preload — qualified or bare — does not
INVALIDATES:   the `architecture_log.md` entry of 2026-10-05 stating the full `tdd` procedure is in the
               implementer's context at start; the `skills:` form for any cross-plugin preload in this
               marketplace
EVIDENCE:      `orchestration_log/recon/2026-10-06/preload-probe/`; this change

## 2026-10-14 — instruction-eval enters the marketplace
KIND:          runnable
FROM → TO:     no plugin measured whether an instruction changes model behavior; eleven plugins → `instruction-eval` 0.1.0 holds eleven skills and the `instruction-eval` CLI. Records are YAML only and written once; judges rate blind; checks gate on measured noise; a neutral reader session reads the records; one refusal type reports every rejected action. Open important findings, eleven listed in the review: records-series: Vocabularies and primitive checks stated twice; records-series: Public surface far wider than the commands; tasks-coverage-revision: Public surface beyond the outermost interface in revision.py; judge: Verdict file with unended transcript counts as failed; judge: Repeated reads and parses; reader-cli: Facts held in two places; reader-cli: File system reached without being handed; reader-cli: Order-of-work text repeats record names; gate-scores: Helpers beneath the barrier are public; tests: Same-named helpers redefined per file; tests: Copy-pasted helpers beyond series_fixtures
WHY:           an instruction's effect was asserted, not measured; the series makes each claim a record a
               later reader re-derives
INVALIDATES:   the count of eleven plugins
EVIDENCE:      spec and journal `orchestration_log/history/2026-10-12/`; review `orchestration_log/recon/2026-10-14/reports/final-review.md`

## 2026-10-16 — agent-conduct 1.8.1 and 1.9.0: idle fix, silent-turn ending, git-etiquette
KIND:          runnable
FROM → TO:     the `check-back` Stop hook treated every task as pending; `work-silently` set no turn ending; no skill carried the owner's version-control orders; agent-conduct 1.8.0 → the `check-back` Stop hook skips tasks whose status is finished or idle and records observed (type, status) pairs in the plugin data directory, because the idle value is undocumented. `work-silently` ends every silent turn with an empty zero-length final message. `git-etiquette` carries the owner's version-control orders. agent-conduct 1.9.0
WHY:           the hook blocked turns over tasks that had already finished; the owner ruled the empty final message the core of silence; the owner's version-control orders lived in no skill
INVALIDATES:   the `agent-conduct` description of 1.8.0 (two skills); any reading of an idle task as pending
EVIDENCE:      `orchestration_log/history/2026-10-12/packet-silence-digest.md`, `packet-vcs-digest.md`, and the events journal `events.md` there; this change

## 2026-10-21 — instruction-eval 0.2.0; manifesto leaves the marketplace
KIND:          runnable
FROM → TO:     `instruction-eval` 0.1.0 declared a dependency on `manifesto`; the marketplace held twelve plugins including `manifesto` 3.2.0 → `instruction-eval` 0.2.0 takes its binding as a plan setting, defaulting to `manifesto@llm-manifestos`, with no `dependencies` entry. `manifesto` is deleted from this repository and from `marketplace.json`; eleven plugins
WHY:           the owner moved the manifesto plugin to the `llm-manifestos` marketplace and ruled "Release 0.2.0 and retire together"
INVALIDATES:   the count of twelve plugins; the `manifesto` dependency of `instruction-eval` 0.1.0; the `manifesto` entry of `capabilities.md`
EVIDENCE:      `orchestration_log/history/2026-10-12/`; this change

## 2026-11-13 — adopt-feedback: review-chain hook retires, check-back counts producing agents
KIND:          runnable
FROM → TO:     dev-cycle's `review-chain.py` ran behind five hook entries and continued the orchestrator's turn with the pending stage's mandate; the `check-back` Stop hook treated every unfinished, non-idle task as pending, so every working-looking agent in a session of hundreds blocked the turn, and teammates had no producing signal; `just hooks-test` ran the dev-cycle tests alone; dev-cycle 1.0.0, agent-conduct 1.10.0 → dev-cycle ships no hook; the orchestrator alone tracks owed reviews in the status file, takes the static gate from the project's own pre-commit config, reads each quality finding's kind label (`[product]`, `[evidence]`, `[structural]`, `[cosmetic]`) without reading bodies, and reads `Ready to merge:` as `Yes`, `With fixes` (cosmetic only, deferred), or `No`; capability boundaries trigger the cosmetic sweep; a caller's implementer rebases onto the integration branch after its callee merges and the branch fast-forwards. `check-back` counts an agent only while its transcript grew since the previous Stop or was written within 120 seconds, joins each teammate to its transcript through `subagents/*.meta.json` by description, and counts shell and Monitor tasks as before. `just hooks-test` lists every marketplace hook and names each one with no test: `agent-conduct/hooks/session-start.sh`. dev-cycle 2.0.0, agent-conduct 1.11.0
WHY:           the owner ruled on the estafette feedback bundles in the 2026-11-13 office-hours round; the feedback overrides the prior text, and tier tables go on purpose. Rulings P0, P1, P2a, P2b, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P15, P16, P17, P18, P19, P20, P22, P23; P14 and P21 leave dev-cycle-lite and instruction-eval unedited
INVALIDATES:   the `dev-cycle` hooks and the `${CLAUDE_PLUGIN_DATA}/review-chain/` state; any reading of the 2026-10-05 and 2026-10-06 entries that places review enforcement in a hook; the 2026-10-16 status list that skipped `idle` tasks; the dev-cycle-only scope of `hooks-test`
EVIDENCE:      `orchestration_log/recon/2026-11-13/reports/owner-rulings-round.md`; `orchestration/MAINTAINERS.md` (figure provenance, P17); `orchestration_log/reference/economics-provenance/`; this change

## 2026-11-13 — adopt-feedback: orchestration-economics replaces tier tables
KIND:          runnable
FROM → TO:     orchestration and research-tree carried model tier tables and dev-cycle-lite fixed agent models; no skill counted the cost of a launch, continuation, or stop; orchestration 5.0.1 → `orchestration-economics` counts each act in usage limit and wall time and chooses model and effort by that count; agentic-delegation and research-tree carry no tier table; agentic-delegation carries the delete-nothing rule, the destructive-operations rules, slug naming, and `TaskStop` then `SendMessage` for a scoped correction to a running agent; dev-cycle names every unit by its slug alone. Versions: orchestration 6.0.0, qa-automation 3.3.0, product-craft 1.2.0, prompt-engineering 2.1.0; dev-cycle-lite and instruction-eval unchanged
WHY:           the owner ruled on the estafette feedback bundles in the 2026-11-13 office-hours round; the feedback overrides the prior text, and tier tables go on purpose. Rulings P0, P1, P2a, P2b, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P15, P16, P17, P18, P19, P20, P22, P23; P14 and P21 leave dev-cycle-lite and instruction-eval unedited
INVALIDATES:   every model tier table and default model in orchestration and research-tree
EVIDENCE:      `orchestration_log/recon/2026-11-13/reports/owner-rulings-round.md`; `orchestration/MAINTAINERS.md` (figure provenance, P17); `orchestration_log/reference/economics-provenance/`; this change

## 2026-12-22 → 2026-12-22 — workflow launches: run-workflow carries the rules, evidence stays in the worktree
KIND:          runnable
FROM → TO:     orchestration 6.0.1 permitted `Agent` launches alone and named no `Workflow` tool, though a session under `ultracode` launched one anyway; dev-cycle 2.0.1 ran every unit through `Agent` and ordered each implementer's evidence file into the project root, a write Claude Code 2.1.355 refuses an isolated agent → agentic-delegation holds one gate, the user's ask or `ultracode`, and orders `orchestration:run-workflow` loaded before any `Workflow` call; that skill writes, launches, logs, corrects, and resumes a run; dev-cycle runs a unit's first attempt and the checks of its integrated branch as workflows, ends a script at the first problem, and fixes through `Agent`; evidence lies in the implementer's worktree and is copied out and compared before the worktree goes. Versions: orchestration 6.1.0, dev-cycle 2.1.0, agent-conduct 1.11.1; dev-cycle-lite unchanged
WHY:           pull request 4 carried the workflow research into the skills; the owner ruled on 2026-12-22 that no plugin ships a script, that the gate and the end at the first problem stand, that the rules take a skill of their own named `run-workflow`, and that copied Claude Code prompts stay out of main
INVALIDATES:   the evidence path under the project root in dev-cycle 2.0.1 and before, and any `Concerns:` line that names its refusal
               the rule that `Agent` is the only launch
               the delegation-log form that expects a return line right after every launch, where a workflow's lines come from its journal after the run
               the compiled files in `.manifestos/` made for orchestration 6.0.1
EVIDENCE:      `orchestration_log/reference/workflows-plugin-implications.md`; `orchestration/MAINTAINERS.md`, Workflow Launches; `orchestration_log/history/2026-10-12/events.md`, 2026-12-22

## 2026-12-22 → 2026-12-22 — dev-cycle 2.2.0: the 2.0.1 text, evidence path corrected, workflow rules apart
KIND:          runnable
FROM → TO:     dev-cycle 2.1.0, on main for two hours, held the workflow rules and some thirty corrections inside the skill, 9,146 tokens against 7,518 in 2.0.1 → the skill and its agents carry the 2.0.1 text with the evidence file placed in the implementer's worktree and moved to the project root before the worktree goes, 7,598 tokens; the workflow rules stand in `dev-cycle:run-as-workflow`, 594 tokens, loaded where agentic-delegation calls for a workflow
WHY:           owner ruling, 2026-12-22: minimum changes to the old version, purely correctness; the ban on an unread usage share stays; workflows detach as a separate skill; token frugality
INVALIDATES:   the dev-cycle part of the entry before this one, the evidence path in the worktree excepted
               each rule dev-cycle 2.1.0 added on staged files, paths dirty at the start, standing worktrees, reruns of the branch checks, changed tests, and merged branches
EVIDENCE:      `orchestration_log/history/2026-10-12/events.md`, 2026-12-22T22:51 and after
