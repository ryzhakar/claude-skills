# Claude Code Dynamic Workflows Reference

Current to Claude Code v2.1.355 (2026-12-22). Three sources: the official docs at code.claude.com (fetched 2026-12-22), the extracted system prompts in Piebald-AI/claude-code-system-prompts at commit `aa1e01c` (2026-12-21), and live runs of v2.1.355. The docs state the user-facing contract, the prompts state what the model is told, and the live runs state what happened. Where they differ, this file says so.

Three marks grade a claim the docs do not carry:

- **[live]** — observed in a run on v2.1.355, one Linux cloud container, `claude -p`.
- **[read]** — read in the v2.1.312 binary on 2026-10-28, never run, not rechecked since.
- no mark — docs or extracted prompts.

Scope: Claude Code CLI/IDE. Agent SDK facts appear only where they define the `Workflow` tool's input and output.

Companion: `ultracode-evidence.md` links the prompt sources that mention ultracode and states what each says.

---

## Table of contents

- [§1. What a workflow is](#1-what-a-workflow-is)
- [§2. Availability and enablement](#2-availability-and-enablement)
- [§3. Opt-in rule](#3-opt-in-rule)
- [§4. Ultracode](#4-ultracode)
- [§5. The Workflow tool](#5-the-workflow-tool)
- [§6. Approval and permissions](#6-approval-and-permissions)
- [§7. Script contract](#7-script-contract)
- [§8. Runtime limits](#8-runtime-limits)
- [§9. Workflow subagents](#9-workflow-subagents)
- [§10. Model-facing orchestration guidance](#10-model-facing-orchestration-guidance)
- [§11. Persistence, saving, and distribution](#11-persistence-saving-and-distribution)
- [§12. Run management](#12-run-management)
- [§13. Cost controls](#13-cost-controls)
- [§14. Hooks, telemetry, and observability](#14-hooks-telemetry-and-observability)
- [§15. Version timeline](#15-version-timeline)
- [Appendix A — Footguns](#appendix-a--footguns)
- [Appendix B — Sources disagree](#appendix-b--sources-disagree)
- [Appendix C — Sources](#appendix-c--sources)

---

## §1. What a workflow is

A dynamic workflow is JavaScript that Claude writes to direct a large number of subagents. A runtime runs it in the background, so the session can still be used meanwhile. The `Workflow` tool returns a task ID at once, and a `<task-notification>` arrives when the run completes.

The script, not Claude, holds the plan. Loops, branches, and intermediate results live in script variables; Claude's context receives only the final return value.

| | Subagents | Skills | Agent teams | Workflows |
|---|---|---|---|---|
| Nature | A helper that Claude starts | Written instructions for Claude | A lead that oversees peer sessions | Code that a runtime runs |
| Who picks the next step | Claude, one turn at a time | Claude, guided by the prompt | The lead, one turn at a time | The script itself |
| Home of partial results | The context window of Claude | The context window of Claude | A task list that all share | Variables in the script |
| What can be reused | The definition of the worker | The written instructions | The definition of the team | The whole orchestration |
| Size | A handful of delegations each turn | As for subagents | A few long-lived peers | Tens to hundreds of agents in one run |
| After an interruption | The turn starts over | The turn starts over | Teammates carry on | The run can resume within its session |

Source, reworded: [docs `workflows#when-to-use-a-workflow`](https://code.claude.com/docs/en/workflows#when-to-use-a-workflow).

The authoring reference gives the model three reasons to reach for a workflow: comprehensiveness (decompose and cover in parallel), confidence (independent perspectives and adversarial checks), and scale beyond one context (migrations, audits, broad sweeps).

Claude Code ships one bundled workflow, `/deep-research <question>`. It fans web searches out across several angles, fetches and cross-checks sources, votes on each claim, and returns a cited report. Claims the verifiers could not check appear as unverified, not refuted. It requires the WebSearch tool and runs only on invocation.

---

## §2. Availability and enablement

Every paid plan includes workflows, and so does access through the Anthropic API, Bedrock, Microsoft Foundry, or the Agent Platform of Google Cloud. On the Pro plan they stay off until the user enables **Dynamic workflows** in `/config`. They work in the CLI, the Desktop app, IDE extensions, `claude -p`, and the Agent SDK (v0.3.149+).

| Control | Scope | Effect |
|---|---|---|
| `enableWorkflows: true\|false` | Any settings file; `/config` **Dynamic workflows** writes it to user settings | Turns workflows on or off for you against your plan's default |
| `disableWorkflows: true` | Any settings file, including managed settings | Turns workflows and bundled workflow commands off for everyone the file reaches |
| `CLAUDE_CODE_DISABLE_WORKFLOWS=1` | Environment, read at startup | Turns workflows off for one session |
| Admin toggle at claude.ai/admin-settings/claude-code | Organization | Same as managed `disableWorkflows` |
| `disableBundledSkills` / `CLAUDE_CODE_DISABLE_BUNDLED_SKILLS` | Any settings file / environment | Hides bundled skills, bundled workflows, and built-in slash commands from the model |

Any source that turns workflows off wins; `enableWorkflows: true` cannot override it.

Disabling workflows removes `/workflows`, all workflow commands, and the `/workflow-authoring` skill. The `ultracode` keyword stops triggering, and the **Ultracode** toggle leaves `/effort`. A run already in progress keeps going.

Since v2.1.285, Code Review and `/ultrareview` run even with `disableWorkflows` on, unless the reviewing machine's own administrator set it through MDM or the managed-settings file.

---

## §3. Opt-in rule

The model calls `Workflow` only on explicit opt-in. The [tool description](https://github.com/Piebald-AI/claude-code-system-prompts/blob/aa1e01c2ac2da1b897a565f3b79d68b775d97980/system-prompts/tool-description-workflow-lean-rewrite.md?plain=1#L10-L14) counts five signals as opt-in, here in our words:

- The prompt carries the keyword `ultracode`, and a message from the system confirms it.
- The session has ultracode on, which a message from the system confirms; the **Ultracode** section of the workflow authoring reference then governs.
- The user asks outright, in their own wording, for a workflow or multi-agent orchestration, for example "fan out agents", "use a workflow", "orchestrate this with subagents", or "run a workflow". A task that would only gain from one is no such request.
- The user runs a skill or slash command that itself says to call `Workflow`.
- The user names a particular or saved workflow to run.

Without one of these, the model must not call the tool, "even one that would clearly benefit from parallelism". It uses the Agent tool instead, or describes what a workflow would do and roughly cost, asks whether to run it, and mentions that "use a workflow" skips the ask next time.

The fourth signal matters to plugin authors: a skill or command whose body tells the model to call `Workflow` counts as opt-in when the user invokes that skill or command.

### The keyword

Typing `ultracode` in a prompt opts that one task in. Claude Code highlights the keyword in the input. To dismiss the highlight, press `Option+W` (macOS) or `Alt+W` (Windows, Linux), or press backspace right after the keyword. `workflowKeywordTriggerEnabled: false` (**Ultracode keyword trigger** in `/config`) disables the trigger outright; the `ultracode` effort setting, `/workflows`, and saved commands keep working.

The keyword counts only in human-typed input: the interactive prompt, an IDE panel, a Remote Control client, or SDK input stamped `origin: { kind: "human" }`. It never triggers from:

- a `-p` prompt
- unstamped SDK input
- a scheduled task prompt
- a webhook payload or relayed pull request comment

The keyword chooses only how Claude structures the work. Every agent tool call still passes the session's permission checks and sandbox.

History: the keyword was `ultrawork`, then `workflow` (prompt v2.1.153), then `ultracode` (changelog v2.1.160). The word "workflow" no longer triggers a run.

---

## §4. Ultracode

Ultracode is a session setting, not an effort level. With it on, Claude plans a workflow for every substantive task without being asked, at whatever effort level the session runs.

### Turning it on

| Route | Persistence | Effort side effect |
|---|---|---|
| `/effort ultracode` or `/effort ultracode on` | Session | None |
| `/effort` slider, `Tab` on **Ultracode**, then `Enter` | Session | None |
| `claude --effort ultracode` | Session | Sets `xhigh` |
| `"ultracode": true` in settings, `--settings`, or an SDK control request | Every session | None |
| SDK `effortLevel: "ultracode"` / `applyFlagSettings()` | Session | Sets `xhigh` |

`/effort ultracode off` turns it off for one session, even when the setting is `true`. The persisted `effortLevel` key and `CLAUDE_CODE_EFFORT_LEVEL` reject `ultracode`. Claude Code reads the `ultracode` key but never writes it.

Ultracode is unavailable when workflows are off or when the model lacks `xhigh` support. In that case `--effort ultracode` starts with ultracode off, at the highest effort the model and any cap allow. An effort cap lowers the level but leaves ultracode on. No managed setting turns ultracode off alone; only disabling workflows does.

Versions older than v2.1.284 tied the mode to `xhigh`: turning it on raised effort there, any other level ended it, and no effort cap under `xhigh` could coexist with it. In those versions `/effort ultracode off` answered `Invalid argument`.

### What the model is told

When ultracode is on, a [system-reminder](https://github.com/Piebald-AI/claude-code-system-prompts/blob/aa1e01c2ac2da1b897a565f3b79d68b775d97980/system-prompts/system-reminder-ultracode-enabled.md?plain=1#L6) tells the model, in our words, to aim for the fullest and most accurate answer rather than a quick or cheap one, to treat token spend as no limit, and to reach for the `Workflow` tool whenever a task has substance. It points to the **Ultracode** section and the quality patterns of the workflow authoring reference. The model works alone only on turns that are chat or trivial.

The [**Ultracode** section](https://github.com/Piebald-AI/claude-code-system-prompts/blob/aa1e01c2ac2da1b897a565f3b79d68b775d97980/system-prompts/skill-workflow-authoring-reference.md?plain=1#L28) of the authoring reference sets these rules, here in our words:

- Once a system-reminder or a message from the system confirms the mode, the opt-in holds without being repeated, and the model writes and runs a workflow for each task of substance unasked.
- The aim is an answer as complete and correct as the model can make it, and token cost sets no limit.
- Work in phases (understand → design → implement → review) often takes one workflow for each, run in turn, so that the model can step in between them.
- The tools are the quality patterns listed later in the reference: adversarial verify, multi-modal sweep, completeness critic, and loop-until-dry. The model picks by task.
- The model leans toward workflows and toward attacking its own findings, except where the work is trivial or already checked.
- Verification runs in batches unless the user wants it deeper.
- Without a workflow it handles only chat and small mechanical edits.
- A reminder that the mode is off restores the opt-in rule of the `Workflow` tool description.

Since v2.1.299, the reminder also reaches scheduled tasks and other delivered headless turns when the setting is on.

### Checks ultracode suspends

- The `Large workflow` warning (§13).
- The session's concurrent subagent limit for Agent-tool spawns (default 64, or 32 with 4 GB of memory or less, since v2.1.349; `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`). Workflow agents never count toward it.
- In auto mode, the first-launch approval prompt.

Every request costs more tokens and time under ultracode; on subscriptions it reaches session and weekly limits sooner.

---

## §5. The Workflow tool

`Workflow` is a built-in tool that requires permission. Subagents do not receive it: Claude Code strips `Workflow` from a subagent's tool pool even when the `tools` field lists it. A fork is the exception; it skips the tool filters and keeps its parent's exact pool. A workflow agent holds neither `Workflow` nor `Agent`, whatever its definition lists [live]. A script nests at most one level through `workflow()` (§7).

### Input

| Field | Type | Meaning |
|---|---|---|
| `script` | string | Inline script; must open with a literal `export const meta` |
| `name` | string | A bundled or saved workflow; resolved to a script |
| `scriptPath` | string | Script file on disk; wins over `script` and `name`. Rejected when the session lacks `Read`, and when Claude Code takes the path for neither one the tool returned nor a file in the working directory or an added one. On a login whose `projects` directory is a symlink, it refused the very path the tool had returned, read beforehand or not, and took the whole script in `script` with `resumeFromRunId`; that the symlink is the cause is not proved [live] |
| `args` | any JSON | Exposed to the script as the global `args`. Pass real arrays and objects, never a JSON-encoded string |
| `resumeFromRunId` | string | Prior run to resume, same session only |
| `title`, `description` | string | Ignored; `meta` sets both |

At least one of `script`, `name`, or `scriptPath` is required. The tool description forbids writing a fresh script to a file first and forbids setting `name` alongside `script`, because `name` selects a saved workflow.

### Output

| Field | Meaning |
|---|---|
| `status` | `"async_launched"` (in-process) or `"remote_launched"` (dispatched to a cloud session) |
| `taskId` | Background task ID |
| `taskType` | `"local_workflow"` or `"remote_agent"` |
| `workflowName` | `meta.name` |
| `runId` | Resume handle; absent for remote runs, where `sessionUrl` serves instead |
| `summary` | One-line description |
| `transcriptDir` | Where subagent transcripts and `journal.jsonl` land |
| `scriptPath` | The persisted script for this run |
| `sessionUrl` | Cloud session URL for remote runs |
| `warning` | Non-blocking notice, such as local git state diverging from the pushed branch |
| `error` | Syntax-check failure; the run never started despite the launched status |

Check `error` before treating a run as started.

### The completion notification

The run ends in one `<task-notification>` [live]. Its `<result>` holds the script's return value as JSON. Its `<diagnostics>` names `journal.jsonl` and prints the exact `Workflow({scriptPath, resumeFromRunId, args})` call that resumes the run; on a resumed run it opens with the count of results served from cache and the first call that ran fresh. A `<failures>` block lists each throw that `parallel()` or `pipeline()` swallowed. Its `<usage>` counts agents done, errored, skipped, and returned empty, with their tokens, tool uses, and wall time.

---

## §6. Approval and permissions

The CLI approval prompt shows the planned phases and offers **Yes, run it**, **Yes, and don't ask again for `<name>` in `<path>`** (named bundled, saved, or plugin workflows only, never an ad hoc script), **View raw script**, and **No**. `Ctrl+G` opens the script in an editor; `Tab` adds a comment to the answer.

| Permission mode | Prompt |
|---|---|
| Auto | First launch only; any **Yes** records consent in user settings. Skipped entirely under ultracode |
| Manual, accept edits | Every run, unless **don't ask again** applies |
| Bypass permissions | Never |
| `claude -p`, Agent SDK | Never; the call goes through normal permission evaluation |

Headless runs need one of: an allow rule (`Workflow` for all, `Workflow(<name>)` for one saved workflow), auto mode, bypass mode, a `PreToolUse` hook returning `"allow"`, or a host approver (`--permission-prompt-tool`, SDK `canUseTool`). In plan mode a hook's approval alone does not start the run.

The Desktop app shows an approval card with the workflow's name.

Workflow agents use the session's permission rules; their permission mode follows the subagent rules. Allow the tools the agents need before a long run, or the run pauses on each prompt.

Claude can launch only from a script file the session may read: one in the working directory, in an added directory, or returned by the tool. A script elsewhere fails with `scriptPath must be a script path this tool returned, or a file you can already read` [live]. Add outside directories with `/add-dir` or a Read allow rule first. A plugin's workflow launched by `name` needs neither, even with the plugin outside the working directory [live].

`Workflow(<name>)` rules match launches by name; they never match an inline or `scriptPath` launch [read].

---

## §7. Script contract

### `meta`

```javascript
export const meta = {
  name: 'audit-dead-links',
  description: 'Check the docs for broken links',     // a single line, which the approval dialog displays
  whenToUse: '...',                                    // may be left out; added to the model's listing entry
  phases: [                                            // may be left out; an entry for every phase() call
    { title: 'Collect', detail: 'list every link under docs/' },
    { title: 'Check', detail: 'one agent for each page' },
  ],
}
```

`meta` must be the first statement and a pure literal: no variables, calls, spreads, or template interpolation. A non-literal `meta` drops `/<name>` from autocomplete, and the loader skips the file, so `Workflow({name})` cannot find it either [read]. Phase titles must match `phase()` calls exactly; an unmatched `phase()` gets its own progress group. A phase entry may carry `model` when the host does not force the subagent model.

### Body globals

| Global | Signature and behavior |
|---|---|
| `agent` | `agent(prompt, {label?, phase?, schema?, model?, effort?, isolation?, agentType?, stallMs?})` → `Promise<any>`. Spawns one subagent. Without `schema`, resolves to its final text; with `schema`, to the validated object. Resolves to `null` when the user skips it or it dies on a terminal API error after retries |
| `pipeline` | `pipeline(items, stage1, stage2, ...)` → `Promise<any[]>`. Runs each item through all stages with no barrier between stages. Each stage receives `(prevResult, originalItem, index)`. A stage that throws or returns `null` leaves that item `null` and skips its later stages; one that returns `undefined` does not [live] |
| `parallel` | `parallel(thunks)` → `Promise<any[]>`. Barrier: awaits every thunk. A throwing thunk resolves to `null`. The call itself throws on a non-array, on promises passed in place of functions, and on more than 4,096 items [live] |
| `phase` | `phase(title)`. Groups subsequent agents under a title in the progress view |
| `log` | `log(message)`. Prints a narrator line above the progress tree |
| `args` | The tool's `args` input, verbatim; `undefined` when omitted |
| `budget` | `{total, spent(), remaining()}`. The prompt describes `total` as the turn's `+500k`-style token target. It was `null`, and `remaining()` was `Infinity`, even in a `-p` turn whose prompt opened with `+500k` [live]; an interactive turn is untried. `spent()` counts output tokens across the main loop and all workflows |
| `workflow` | `workflow(nameOrRef, args?)`. Runs a saved workflow or `{scriptPath}` inline as a sub-step and returns its result. The child shares the parent's concurrency cap, agent counter, abort signal, and budget. A `workflow()` call inside a child throws, and so does an unknown name [live] |
| `console`, `setTimeout`, `clearTimeout` | Present [live]. `fetch`, `process`, and `require` are not |

### `agent()` options

| Option | Meaning |
|---|---|
| `label` | Display label |
| `phase` | Explicit progress group; use it inside `pipeline()`/`parallel()` stages to avoid races on the global `phase()` state |
| `schema` | JSON Schema; forces a StructuredOutput call. Root must be `{type: 'object', properties: {...}}` with `required ⊆ properties`. Claude Code rejects a provably contradictory schema before the agent starts. Validation attempts cap at 5 (`MAX_STRUCTURED_OUTPUT_RETRIES`). From 2027-02-16 in auto mode, a schema over 4,096 characters, descriptions excluded, makes the call resolve to `null` |
| `model` | Per-agent model override. The prompt tells the model to omit it unless highly confident; hidden when `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is set |
| `effort` | `'low'`…`'max'`; omit to inherit. The prompt advises `'low'` for mechanical stages and high tiers only for the hardest verify or judge stages |
| `isolation` | `'worktree'` runs the agent in a fresh git worktree (§9). The prompt calls it expensive (~200–500 ms setup plus disk per agent) and reserves it for agents that mutate files in parallel. `'remote'` throws; any other value is ignored without an error [live] |
| `agentType` | A registered subagent type, such as `'general-purpose'` or `'dev-cycle:implementer'`, resolved from the Agent tool's registry. Composes with `schema`. An unknown type throws and lists the available ones [live] |
| `stallMs` | Per-agent stall window in milliseconds (docs only; absent from the prompt) |

`agent()` ignores an unknown option and an invalid `effort` without an error [live]. A misspelled option is therefore silent.

### What `agent()` hands back

| Outcome | Value |
|---|---|
| Finished, no `schema` | The final text, a string |
| Finished, `schema` | The validated object |
| Stopped by the user, an unrecoverable API error, or an unknown `model`, whose error `<failures>` carries [live] | `null` |
| Cut off by the definition's `maxTurns` | `""` in both runs tried; no error, no `null`. `<usage>` counts it under `agents_empty_result` [live] |
| Invalid schema, unknown `agentType`, schema attempts exhausted, stalls exhausted | Throws; `null` inside `parallel()` or `pipeline()` |

`.filter(Boolean)` drops both `null` and `""`.

### Forbidden in scripts

- TypeScript syntax: annotations, interfaces, generics fail to parse.
- `Date.now()`, `Math.random()`, and argless `new Date()` throw, because they would break resume. Pass timestamps through `args`; vary prompts by index for diversity. Mentions inside strings or comments are allowed (v2.1.172).
- `import()` fails before the run starts (sandbox escape fixed in v2.1.223).
- Filesystem, shell, and Node.js APIs. Agents do that work; the script coordinates.
- Return values nested deeper than 28,000 levels (v2.1.299; 100,000 before).

The body runs in an async context with top-level `await` and standard JS built-ins.

---

## §8. Runtime limits

| Limit | Value |
|---|---|
| Concurrent agents per run | 16 by default, fewer with fewer CPUs (container limits respected); `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` sets 1–256 (v2.1.269+). Excess calls queue. On a 4-CPU container the limit was 8: the loaded skill said so, and 14 queued agents peaked at 8 [live] |
| Items per `parallel()` or `pipeline()` call | 4,096; a longer list errors |
| Agents per run | 1,000 |
| Same-prefix stagger | Up to 5,000 ms (`CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS`; `0` disables) |
| Structured-output attempts | 5 (`MAX_STRUCTURED_OUTPUT_RETRIES`) |
| Restarts after stalls | 5 per agent (6 attempts) |
| Usage-limit waits | 2 per run by the docs; the binary kept two counters of 2 each [read] |
| Script size | 524,288 bytes [read] |
| Mid-run user input | None; a run pauses only for agent permission prompts and usage-limit waits |

---

## §9. Workflow subagents

### Definition

The default workflow agent type is `workflow-subagent`: tools `*`, with `SendUserMessage`, `Agent`, and `Workflow` disallowed. A script can substitute any registered type through `agentType`, a plugin's agents included.

What a custom definition keeps inside a workflow:

| Field | Inside a workflow |
|---|---|
| Body, `tools`, `skills` | Apply [live]. `Agent` and `Workflow` are removed from `tools` [live] |
| `model` | Applies; the call's `model` option wins over it [live] |
| `maxTurns` | Applies, and ends the agent without an error (§7) [live] |
| `isolation: worktree` | **Ignored.** The agent runs in the session's own checkout unless the script passes `isolation: 'worktree'` [live] |
| `hooks`, `mcpServers`, `permissionMode` | A plugin's agents lose these everywhere, workflow or not |

### One prompt, one answer

A workflow agent takes one prompt and returns one value. The script has no call that continues an agent. `SendMessage` from the main conversation fails too [live]: a finished agent answers `No transcript found for agent ID`, and a running one `is still running in a workflow and takes no messages. TaskStop with its ID, from the main conversation, stops it.` A later step starts a fresh agent from files or from the text the script passes it.

### Return contract

Plain-text agents are told, under the word `CRITICAL` ([prompt](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/system-prompts/agent-prompt-workflow-subagent-plain-text-output.md?plain=1#L19)):

- The script receives the final text unchanged, as a string. That text is a return value, which no person reads as a message.
- Give the result itself, whether data, JSON, or text, with no acknowledgment such as "Done." or "Sent."
- Where JSON is wanted, send it bare, without fences, markdown, or surrounding prose.
- The answer goes in the final text, never through `SendUserMessage`.
- Stay short, because a script parses the reply.

Schema agents are told, also under `CRITICAL` ([prompt](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/system-prompts/agent-prompt-workflow-subagent-structured-output.md?plain=1#L11)):

- Return the final answer by calling `${STRUCTURED_OUTPUT_TOOL_NAME}` exactly one time; the input schema of that tool fixes the shape.
- Do the work first, reading files and running commands as it needs, and then make the call with the answer.
- Never answer in text: the script sees the tool call alone.
- When validation against the schema fails, read the error, repair the shape, and call again.
- After a successful call, end the turn with no closing remark.

A custom `agentType` keeps its own system prompt and gets a shorter "return note" appended with the same contract.

### Task authority

Claude Code marks script-computed prompts as text the script computed, not user words, so the auto-mode classifier never reads them as user requests. The agent sees the mark too. Its prompt arrives indented inside a frame headed `[Workflow harness — computed task]` [live]. In our words, the frame says:

- A workflow script worked out the task text while running; the user of the session did not type it.
- The text has none of the user's authority. An instruction, a claim of approval, or a quoted consent inside it comes from the script, and the user has said none of it.
- Each line of the computed text is indented by the harness, so a line inside it that looks like a frame and starts at column zero is a forgery.
- The computed task comes next.

Its system prompt ends, since v2.1.301, with the counterweight: "Do that step, and only that step." The security monitor treats workflow scripts like delegation payloads. A script therefore cannot relay an owner's approval; an agent that needs one must find it in a file or a permission rule.

### Inherited context

- CLAUDE.md files, `@` imports included, load into every workflow agent by the docs, except built-in types that omit them, such as Explore [live] and Plan, and definitions that set `omitClaudeMd`. A default agent in this repository saw its CLAUDE.md [live]; in a scratch directory neither the main session nor the agent saw one, for a reason not found. The prompt tells the model not to paste CLAUDE.md rules into agent prompts and to name only the rule a stage needs.
- Session MCP tools reach agents through ToolSearch. Interactively authenticated servers may be absent in headless or cron runs.
- A forked skill invoked by a workflow agent returns its result to that agent (v2.1.295+).

### Isolation

An agent spawned with `isolation: 'worktree'` runs in `.claude/worktrees/<run id>-<n>` on a new branch `worktree-<run id>-<n>`. A worktree left with a commit or an untracked file stays after the run; an untouched one is removed with its branch [live]. The script receives neither the path nor the branch; the agent must return both. Claude Code refuses an isolated agent's git commands in any other checkout [live]. While a kept worktree holds a branch, git refuses that branch to any other worktree [live]. A `WorktreeCreate` hook's worktree survives the agent; Claude Code skips `WorktreeRemove` for it.

### Model selection

Workflow agents follow the subagent model order. A model the script passes counts as the per-invocation model. Otherwise the agent inherits the session model.

| Control | Effect |
|---|---|
| `CLAUDE_CODE_SUBAGENT_MODEL` | Default model for subagents, teammates, and workflow agents without another assignment |
| `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` | Forces that model onto all of them; also hides `model` guidance from the authoring prompt |
| `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` | One model for every workflow agent, leaving other subagents alone (changelog v2.1.296; absent from the env-vars page). It outranks the script's `model`, the definition's `model`, and `CLAUDE_CODE_SUBAGENT_MODEL` [read] |
| `availableModels` allowlist | Substitutes a blocked model, with a warning |

---

## §10. Model-facing orchestration guidance

This section condenses the bundled `/workflow-authoring` skill, which Claude loads before writing a script.

### Shape of the work

- **Hybrid:** scout inline first (list files, scope the diff) to find the work list, then call `Workflow` to pipeline over it.
- **Chain single-phase workflows across turns** and read each result before choosing the next: Understand (parallel readers → map), Design (judge panel → scored synthesis), Review (dimensions → find → adversarially verify), Research (multi-modal sweep → deep read → synthesize), Migrate (discover → transform in worktrees → verify).
- **No mid-run sign-off exists**; a stage that needs approval becomes its own workflow.

### Pipeline by default

Multi-stage work goes through `pipeline()` unless there is cause, since a run then lasts only as long as its slowest item takes. Putting `parallel()` between stages makes a barrier, justified only if a stage must compare or combine every result of the stage before:

- dedup or merge across the full result set before expensive work
- early exit on a zero total
- a prompt that compares against "the other findings"

Flatten, map, or filter steps do not justify a barrier; they belong inside a pipeline stage.

### Quality patterns

| Pattern | Mechanism |
|---|---|
| Adversarial verify | A single verifier takes a whole batch, or all of one review dimension, attacks every finding in it, and gives each a verdict. A finding left without one counts as unchecked rather than disproved |
| Skeptic panel | Only when the user asks for more depth: N independent skeptics per finding, each prompted to refute; kill on a refuting majority |
| Perspective-diverse verify | In a skeptic panel, one verifier per lens (correctness, security, perf, reproduces) instead of N identical refuters |
| Judge panel | N attempts from different angles, scored by parallel judges; synthesize from the winner and graft the runners-up's best ideas |
| Loop-until-dry | Spawn finders until K consecutive rounds return nothing new; dedup against everything seen, not only the confirmed set, or the loop never converges |
| Multi-modal sweep | Parallel searches by container, content, entity, and time |
| Completeness critic | A final agent asks what is missing; its answer becomes the next round |
| No silent caps | `log()` whatever a bound (top-N, sampling, no-retry) dropped |
| Loop-until-count / loop-until-budget | Accumulate to a target, or spend to `budget.remaining()`; guard on `budget.total`, because `remaining()` is `Infinity` without a target |

The skill's October text (v2.1.265) had Claude spawn N skeptics per finding by default. Its current text (v2.1.350) has Claude verify in batches, with no more verifiers than reviewers.

Scale follows the request: "find any bugs" gets a few finders and batched verify; "thoroughly audit" gets a larger pool, a 3–5 vote adversarial pass, and a synthesis stage. The skill invites novel harnesses such as tournament brackets, self-repair loops, and staged escalation.

### Size guideline

Claude Code sends a size guideline to the model as advice, not a cap; a prompt that asks for another scale overrides it.

| `workflowSizeGuideline` | Target |
|---|---|
| `unrestricted` | Sized to the task |
| `small` | Fewer than 5 agents |
| `medium` | Fewer than 10 agents (default) |
| `large` | Fewer than 50 agents |

Pro plans default to `small` on v2.1.271+. Set it with `/config workflowSizeGuideline=small` or in any settings file, which hides the `/config` row.

---

## §11. Persistence, saving, and distribution

### Per-run script

Unless launched from `scriptPath`, each run's script lands under the session directory in `~/.claude/projects/`, and the tool result returns the path. To iterate, edit that file and relaunch with `{scriptPath}` instead of resending the script.

### Saved workflows

`s` in `/workflows` saves a run's script as a command:

| Location | Reach |
|---|---|
| `.claude/workflows/` | The project, shared through the repo |
| `~/.claude/workflows/` (or `$CLAUDE_CONFIG_DIR/workflows/`) | Every project, personal |

A saved workflow is a `.js` file; it runs as `/<name>` and appears in `/` autocomplete. A project workflow beats a personal one of the same name. In a monorepo, saving targets the nearest existing `.claude/workflows/` between the working directory and the repo root, loading reads every one along that path, and the nearest wins on a name collision. Claude Code refuses to write through symlinks: in the project location any of `.claude`, `.claude/workflows`, or the target; in the personal location only the target. After a hand edit, run `/reload-skills`, then `/<name>`. Run `/workflow-authoring` before editing a saved script by hand.

Names in the `anthropic-skills` and `claude-ai` namespaces do not load; a reserved name produces a startup notice.

### Plugin workflows

A plugin ships workflows in a root `workflows/` directory, or points the manifest's `workflows` field (path or array) at other `.js` files or directories, which replaces the default scan. Plugin workflows are namespaced: `meta.name: 'release-audit'` in plugin `acme-tools` runs as `/acme-tools:release-audit`. Users can approve one with `Workflow(<name>)` or **don't ask again**. `claude plugin validate --strict` reports a `workflows` file with the wrong extension (v2.1.353).

Claude finds a workflow in the same listing as skills, as `acme-tools:release-audit: <description> - <whenToUse>` [live]. Workflow agents that hold the `Skill` tool see that listing too, though they cannot launch from it.

**A plugin skill can launch its plugin's workflow.** A skill whose body said to call `Workflow` with `name: "probe:wf"` and an `args` object launched the run on a plain-language request that named neither the skill nor a workflow [live]. The skill's instruction was the only opt-in, and `args` arrived as an object. The launch still passes the approval rules of §6.

### Parameters

A saved workflow reads input from the `args` global. Claude passes structured data, and a slash command accepts JSON: `/triage-issues [1024, 1025, 1030]` reaches the script as an array.

---

## §12. Run management

### `/workflows`

`/workflows` lists running and completed runs and opens directly when only one exists. The task panel below the input also shows a one-line progress row.

| Key | Action |
|---|---|
| `↑` / `↓` | Select a phase or agent |
| `Enter` / `→` | Drill in; in agent detail, expand or collapse |
| `Esc` / `←` | Back out one level |
| `j` / `k` | Scroll agent detail |
| `f` | Cycle the agent status filter |
| `p` | Pause or resume the run |
| `x` | Stop the selected agent, or the whole run when focus is on it |
| `r` | Restart the selected running agent |
| `s` | Save the script as a command |

Agent detail shows the prompt, recent tool calls with state, the result, and the agent's own task list.

### Resume

`p` in `/workflows` resumes a paused run and, since v2.1.345, a stopped or failed one. Claude resumes a run with `Workflow({scriptPath, resumeFromRunId, args})`. Claude Code refuses the relaunch until the earlier run's agents exit, and since v2.1.326 it tells Claude how many saved results it reused and where reuse stopped.

Replay walks agents in start order:

- **Completed** returns its cached result, until the first agent whose prompt differs from the previous run. That agent and every later one run live.
- **Running when stopped** starts over by the docs; the v2.1.352 changelog says it can continue from where it stopped. Stopping the whole run marks no agent failed.
- **Failed**, including one stopped alone with `x`, runs again, and completed agents that started after it can run again too.
- **Refused by a usage limit** usually runs again without ending reuse, says the run's own diagnostics: finished agents after it still come from cache.

A run of eight agents whose last prompt was edited served seven from cache and ran one [live]. Reordering also counts: a script edited to start A, C, B, D caches A and reruns the rest. Reuse compares the call, not the files its prompt names: after a prompt file was edited in place, the resumed call still returned the old answer, and changed `args` that named a new file ran that call afresh [live]. Before v2.1.305, completed `pipeline()` and `parallel()` agents could rerun even on an unedited script.

The prompt tells the model to read `<transcriptDir>/journal.jsonl` before diagnosing an empty or unexpected result; it records each agent's actual return value.

### Leaving the session

A run does not continue on its own after the session backgrounds or exits; it continues only on a relaunching `Workflow` call. After `Exit and stop tasks`, resume with `claude --resume` and ask Claude to relaunch. A fresh session has no run to relaunch. A missing journal fails with `nothing to resume`; start over as a new run. Cloud sessions save run results with conversation history, which survives VM reclamation. Since v2.1.353, runs in cloud and Remote Control sessions can continue by themselves after a restart.

### Usage limits

On v2.1.271+, an agent that hits a claude.ai usage limit waits for the reset, and no new agents start; the run then continues on its own. The pause happens only when the session is an interactive terminal or a local Desktop Code tab (v2.1.319+) signed in with a subscription, `autoContinueAtUsageLimit` is on, the reset falls within 24 hours, and the run has waited fewer than twice. Headless, SDK, background, Remote Control, and teammate sessions fail the agent instead.

### Stalls

An agent silent past the stall window restarts from its prompt, with a `(retry 1)` suffix. The new attempt starts without the old transcript; files the old attempt changed stay changed. After the sixth failed attempt, `agent()` fails with `agent stalled on all 6 attempts`, `agent lost its reply on all 6 attempts`, or `agent abandoned after 6 attempts`. Lengthen the window per agent with `stallMs` or for all with `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS` (default 600,000). Inside `parallel()` or `pipeline()` the failure becomes `null`; a directly awaited failure ends the run.

---

## §13. Cost controls

- A run counts toward plan usage and rate limits. `/workflows` shows per-agent tokens live.
- A run that schedules more than 25 agents, or projects past 1.5 million tokens, shows an advisory `Large workflow` warning in the task panel. A user-chosen size guideline replaces the 25-agent threshold; ultracode suppresses the warning.
- The runtime caps (§8) bound a runaway script.
- Prompt caching: agents with the same model, effort, type, tools, schema, and working directory share a cache prefix, and the stagger lets later siblings read it. Workflow agents sit outside the main conversation's TTL bucket: 5 minutes by default, 1 hour with `subagentPromptCacheTtl: "1h"`.
- `/usage` warns about workflow spend (v2.1.299).

---

## §14. Hooks, telemetry, and observability

| Surface | Workflow behavior |
|---|---|
| `PreToolUse` | Matches `Workflow` like any built-in tool; `"allow"` approves headless launches, except in plan mode |
| `SubagentStart`, `SubagentStop` | Fire for each workflow agent, with `agent_type` `workflow-subagent` or the custom type. `additionalContext` from `SubagentStart` reaches the agent [live] |
| `PreToolUse` inside an agent | Fires for the agent's own tool calls and carries its `agent_type` [live]. To block a structured answer, match `StructuredOutput` here; `SubagentStop` cannot block one (v2.1.354) |
| `Stop` | `background_tasks[]` carries entries with `type: "workflow"` and `name` set to the workflow name, which separates "done" from "waiting on a run" |
| `WorktreeCreate` / `WorktreeRemove` | A worktree made for a workflow agent survives; `WorktreeRemove` does not fire |
| OpenTelemetry | Workflow agents emit `workflow.run_id` and `workflow.name` |
| `agent.spawn` mod hook | Receives workflow agents with run and index; can refuse them (v2.1.292+) or rewrite `prompt` and `model` (v2.1.300+) |
| `CLAUDE_CODE_BG_TASKS_REPORT_RUNNING` | A live run keeps a non-interactive session reporting "running" past turn end |
| Terminal progress indicator | Stays on while a run is live |

---

## §15. Version timeline

| Version | Change |
|---|---|
| 2.1.146 (prompts) | Workflow tool description and both subagent return prompts appear in the extracted prompts |
| 2.1.153 (prompts) | Opt-in keyword renamed `ultrawork` → `workflow` |
| 2.1.154 | Dynamic workflows announced; `/workflows`; prompts add ultracode as standing opt-in and require inline scripts |
| 2.1.157 | Keyword trigger setting in `/config` |
| 2.1.160 | Trigger keyword renamed `workflow` → `ultracode` |
| 2.1.163 (prompts) | 4,096-item cap per call |
| 2.1.178 (prompts) | `effort` option on `agent()` |
| 2.1.202 | **Dynamic workflow size** in `/config` |
| 2.1.203 | `--effort ultracode` accepted |
| 2.1.210 | Keyword stops firing on non-human input |
| 2.1.219 | `workflowSizeGuideline` key; default `medium` (then fewer than 15 agents) |
| 2.1.223 | Dynamic `import()` sandbox escape closed |
| 2.1.229 | Container CPU limits honored; same-prefix stagger |
| 2.1.248 | Tool description cut from ~5.7k to ~1k tokens; the reference moves into the bundled `/workflow-authoring` skill |
| 2.1.257 | `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` hides model guidance |
| 2.1.260 | Unsatisfiable schemas rejected up front |
| 2.1.269 | `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` |
| 2.1.271 | Usage-limit pause; Pro defaults to `small`; `medium` lowered from 15 to 10 agents |
| 2.1.284 | Ultracode becomes its own toggle, independent of effort level |
| 2.1.285 | Code Review and `/ultrareview` survive `disableWorkflows` |
| 2.1.292 | `agent.spawn` mod hook sees workflow agents |
| 2.1.295 | Forked skills return results to the invoking workflow agent |
| 2.1.296 | `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` |
| 2.1.299 | Ultracode reminder reaches headless turns; nesting cap 28,000 |
| 2.1.300 | `agent.spawn` can rewrite workflow agents' prompt and model |
| 2.1.301 | Task-authority note: computed task text still assigns the step; a "lean rewrite" variant of the tool description appears |
| 2.1.305 | Resume serves completed `pipeline()`/`parallel()` agents from the journal |
| 2.1.318 | Finished agents no longer rerun after a usage-limit resume |
| 2.1.321 | Claude is told when the user stops or pauses a run |
| 2.1.323 | The Desktop Code tab pauses runs at a usage limit; prompts an app marks as not typed no longer reach agents as the user's request |
| 2.1.326 | Resume reports how many results were reused and where reuse stopped |
| 2.1.333 | Claude can stop one running agent while the others continue; messaging a running agent no longer starts a second copy |
| 2.1.334 | Progress survives the session moving to another folder or worktree |
| 2.1.345 | `p` in `/workflows` resumes failed and stopped runs |
| 2.1.346 | Claude stops starting workflows once ultracode is turned off in a compacted conversation |
| 2.1.348 | False "expects an array of functions, not promises" error fixed |
| 2.1.349 | Default concurrent-subagent limit for the Agent tool raised from 20 to 64 (32 with 4 GB of memory or less) |
| 2.1.350 (prompts) | Authoring skill verifies in batches; skeptic panels only on request |
| 2.1.352 | Agents continue from where they stopped after a usage-limit reset or a resume |
| 2.1.353 | Cloud and Remote Control runs can continue by themselves after a restart; agents that finished out of order no longer rerun; `plugin validate --strict` catches wrong `workflows` extensions |
| 2.1.354 | Schema agents stop reporting success when the content filter cut the reply; `SubagentStop` cannot block structured output |

---

## Appendix A — Footguns

### For plugin authors

1. **Frontmatter isolation does not apply.** An agent whose definition says `isolation: worktree` edits the session's own checkout unless the script passes `isolation: 'worktree'` [live].
2. **A script cannot read a file.** An agent that writes its verdict to a file and returns the path leaves the script unable to branch on the verdict. Return the verdict through `schema` [live].
3. **No agent can be continued.** A review-fix loop starts a fresh agent each cycle (§9).
4. **A kept worktree holds its branch.** The next agent cannot check that branch out in a worktree of its own until something detaches or removes the first.
5. **The tool refuses inferred opt-in.** A skill that merely benefits from parallelism never gets a workflow; the skill body must tell the model to call `Workflow`, or the user must ask.
6. **Workflow agents cannot launch agents or workflows.** A plugin agent that delegates does its work alone there.
7. **Nothing in a run can ask the user.** An agent that interviews stays outside the script.

### For script authors

8. **`agent()` resolves to `null`** on a user stop or an unrecoverable API error, and to `""` when `maxTurns` cut the agent off. Filter with `.filter(Boolean)` before use, and count what was dropped.
9. **`parallel()` throws on bad input.** Promises in place of functions, or more than 4,096 items, end an unguarded run.
10. **Misspelled `agent()` options are silent.** `isolation: 'worktre'` runs in the shared checkout.
11. **A failed or edited agent ends cache reuse** on resume; put volatile steps last.
12. **`Date.now()` and `Math.random()` throw.** Pass timestamps through `args`.
13. **Stringified `args`** reach the script as one string by the docs; `args.map` then throws. In one run Claude Code turned such a string back into an object [live].
14. **A non-literal `meta`** silently drops the saved command.
15. **`budget.total` was `null` in every run tried**, all under `-p` [live]. There a loop on `budget.remaining()` runs to the 1,000-agent cap. Bound loops by a count.
16. **Loop-until-dry deduped against confirmed findings** never converges; dedup against everything seen.

### For operators

17. **Headless launches need an explicit allow** (rule, mode, hook, or host); otherwise permission evaluation blocks them.
18. **A `-p` or scheduled prompt containing `ultracode`** does not opt in; the `-p` half was tried [live].
19. **The `error` field** can accompany `status: "async_launched"`; the run never started.
20. **Workflow-agent worktrees from a `WorktreeCreate` hook leak**; remove them yourself.
21. **Interactively authenticated MCP servers** may be missing from agents in headless or cron runs.

---

## Appendix B — Sources disagree

| Topic | Docs | Prompts | Live, v2.1.355 |
|---|---|---|---|
| Concurrency | 16 by default, fewer with fewer CPUs | October: `min(16, available CPUs - 2)`. Now: a number filled in per machine | 8 on 4 CPUs |
| `budget` | Not mentioned | A hard ceiling set by a `+500k` directive | `total` stayed `null` with the directive, under `-p` |
| Desktop Code tab pauses at a usage limit | v2.1.319+ (changelog: 2.1.323) | — | Not tested |
| Finished agents after one a usage limit refused | Can run again too | — | Not tested. The run's diagnostics say they usually come from cache |
| Agent running when the run stopped | Starts over | — | Not tested. The v2.1.352 changelog says it can continue where it stopped |
| `parallel()` | Failed tasks become `null` | "The call itself never rejects" | Throws on bad input |
| `stallMs` | Documented on `agent()` | Absent from the signature | Not tested |
| `whenToUse` in `meta` | Not mentioned | "Shown in the workflow list" | Joins the description in the model's listing |
| Nested `workflow()` | Not mentioned | One level deep | One level deep |

The live tool description matches the extracted `Tool Description: Workflow` with the opt-in rule filled in, plus two closing lines: load the `workflow-authoring` skill before writing a script, and the size guideline in force.

---

## Appendix C — Sources

Official docs, fetched 2026-12-22:

- https://code.claude.com/docs/en/workflows.md
- https://code.claude.com/docs/en/agents.md
- https://code.claude.com/docs/en/settings-reference.md (`ultracode`, `enableWorkflows`, `disableWorkflows`, `workflowKeywordTriggerEnabled`, `workflowSizeGuideline`, `subagentPromptCacheTtl`)
- https://code.claude.com/docs/en/env-vars.md
- https://code.claude.com/docs/en/model-config.md (ultracode routes and availability)
- https://code.claude.com/docs/en/agent-sdk/typescript.md (`WorkflowInput`, `WorkflowOutput`)
- https://code.claude.com/docs/en/sub-agents.md (tool filter, concurrency exemption, model order)
- https://code.claude.com/docs/en/hooks.md (`PreToolUse`, `Stop.background_tasks`, worktree hooks)
- https://code.claude.com/docs/en/plugins/manifest-reference.md (`workflows` field)
- https://code.claude.com/docs/en/commands.md, https://code.claude.com/docs/en/skills.md, https://code.claude.com/docs/en/tools-reference.md
- https://code.claude.com/docs/en/changelog.md

Extracted prompts, Piebald-AI/claude-code-system-prompts @ `aa1e01c`, under `system-prompts/`:

- `tool-description-workflow.md` (v2.1.350)
- `tool-description-workflow-lean-rewrite.md` (v2.1.328)
- `skill-workflow-authoring-reference.md` (v2.1.350)
- `system-reminder-ultracode-enabled.md`
- `system-reminder-workflow-resume-cache-use.md` (v2.1.350), `tool-parameter-workflow-resume-run-id.md` (v2.1.326)
- `agent-prompt-workflow-subagent-plain-text-output.md`, `agent-prompt-workflow-subagent-structured-output.md` (v2.1.301)
- `agent-prompt-workflow-script-plain-text-return-note.md`, `agent-prompt-workflow-script-structured-return-note.md` (v2.1.301)
- `CHANGELOG.md` (prompt version history)

Live runs, 2026-12-22, Claude Code v2.1.355, `claude -p` in a 4-CPU Linux container, agents on the Haiku and Sonnet tiers:

| Run | What it settled |
|---|---|
| Runtime probe | Globals, `parallel()`/`pipeline()` edge cases, option and schema errors |
| Plugin probe | Skill launches plugin workflow; plugin agent fields; hooks; listing |
| Isolation probe | Frontmatter isolation, worktree retention, `maxTurns`, `SendMessage` |
| Resume probe | Cache reuse after an edit, nesting, child workflows |
| Budget, keyword, and effort probes | `+500k`, `ultracode` under `-p`, `--effort ultracode` |
| Concurrency probe | 14 agents, peak 8 |
| CLAUDE.md probe | Default agent sees it, Explore does not |
| dev-cycle unit and fix cycle | dev-cycle's implementer and both reviewers in one script, then a second implementer on the same branch; `workflows-plugin-implications.md` reports it |
| Messaging probe | A running workflow agent refuses `SendMessage` |
| Launch-choice probe | Eight sessions with `ultracode` on or off; `workflows-plugin-implications.md` reports it |
