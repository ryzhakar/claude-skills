# Workflows: Implications for orchestration and dev-cycle

What dynamic workflows and `ultracode` change for the two plugins, for the owner redesigning them. The runtime itself is described in `workflows-reference.md`; the prompts behind `ultracode` are in `ultracode-evidence.md`.

Pinned to orchestration 6.0.1, dev-cycle 2.0.1, and Claude Code v2.1.355. Line numbers point into those plugin versions. **[live]** marks what a run on 2026-12-22 showed; the runs used a toy repository, and most ran once. Everything unmarked follows from the plugin text or the reference. Recommendations are named as such.

Short names below: `AD` is `orchestration/skills/agentic-delegation/SKILL.md`, `RT` is `orchestration/skills/research-tree/SKILL.md`, `OE` is `orchestration/skills/orchestration-economics/SKILL.md`, and `DC` is `dev-cycle/skills/dev-cycle/SKILL.md`.

---

## 1. Summary

1. **`ultracode` already changes what orchestration does.** With it on, the same `/orchestration:agentic-delegation` request ended in a `Workflow` launch instead of `Agent` launches [live]. The skill has no rule for that tool.
2. **dev-cycle's agents run in a workflow unchanged, if the script supplies the worktree.** An implementer and both reviewers completed one unit from one script [live].
3. **The gain is the orchestrator's context.** Four agents cost the main conversation one notification instead of four [live].
4. **The price is warm continuation.** Nothing can continue a workflow agent, and both plugins prefer continuing a warm agent to launching a fresh one.
5. **Recommendation:** move fan-outs and the fixed part of the unit loop into workflows shipped by the plugins; keep interviews, judgments, and routing in the conversation; keep the `Agent` route for sessions with workflows off.

---

## 2. What the plugins do today under `ultracode`

Each row is one headless session on the Opus tier, stopped at its first launch [live].

| Request | `ultracode` | First launch |
|---|---|---|
| `/orchestration:agentic-delegation` + review four modules | on | One `Workflow` |
| The same, second session | on | One `Workflow` |
| The same | off | One `Agent` |
| The same review, no skill | on | One `Workflow` |
| `/dev-cycle:dev-cycle` + build a two-part spec | on | Two `Agent` launches, a scout and a meter |

Under orchestration, the model kept the skill's habits around the new tool. It wrote prompt files, appended one launch line per planned agent to the delegation log, and passed `model` and `effort` on every `agent()` call. It then put the wave into one script.

Three rules do not survive the move:

- **`AD` L13–28 permits only `Agent` launches.** The `Workflow` call falls outside the Permitted column, and the instruction to hold every Forbidden entry does not name it.
- **`AD` L118–140 logs an agent id for each launch.** A script's agents return no id to the orchestrator, so the return lines cannot be written.
- **`AD` L32 and L385 continue agents by `SendMessage`.** The call fails for a workflow agent (§4).

dev-cycle's launches stayed on `Agent`. One session, stopped at its scouts, shows nothing about the build phase.

---

## 3. Where each step fits

**Fits** means that code can decide the next step from structured returns. **Stays** means that the step needs the user, the orchestrator's judgment, or a warm agent.

### orchestration

| Step | Fit | Why |
|---|---|---|
| Fan-out by entity, aspect, source (`AD` L88–94) | Fits | Independent agents; one notification replaces N |
| Shared body file plus a target (`AD` L208) | Fits | The script holds the list; each prompt stays three lines |
| Map-reduce, speculative launch (`AD` L342) | Fits | `parallel()`, then one agent over the records |
| Chained pipeline (`AD` L344) | Fits | `pipeline()` removes the notification between stages |
| Survey, then verify, within a research phase (`RT` L223–238) | Fits | Which records enter verification becomes a filter over `schema` returns |
| Gates between research phases (`RT` L176–199) | Stays | The orchestrator decides to stop early, deepen, or repeat |
| Mid-flight correction (`AD` L383–387) | Stays | A workflow agent can be stopped alone, not redirected |
| Resolver and spot checks (`AD` L477–479) | Fits | An extra stage of the same script |

Split a research tree into one workflow per phase, not one for the whole tree. The gate between phases is where the orchestrator earns its place, and a script cannot return for a decision and then go on.

### dev-cycle

| Step | Fit | Why |
|---|---|---|
| Spec interview (`DC` L93–101) | Stays | No workflow agent can ask the user |
| Plan, variant choice, usage share (`DC` L139–145, L177–179) | Stays | Judged from counted history, before launch |
| Implement, spec review, quality review (`DC` L171, L243, L271) | Fits | Fixed order; each verdict is one word [live] |
| Fix cycles, capped at three (`DC` L311–313) | Fits, with a loss | A loop counts to three without fail, but each fix starts cold (§4) |
| `NEEDS_CONTEXT`, `BLOCKED` (`DC` L211–213) | Stays | The run returns the report; the orchestrator routes it |
| `Risks for the lead` (`DC` L275) | Stays | Return the section's text through `schema`; judge it after the run |
| Integration, one unit at a time (`DC` L337) | Stays | Units finish in separate runs; one queue must order the merges |
| Three hypotheses (`DC` L327–331) | Fits | Fan-out plus a comparison |
| Cross-cutting review, one agent per concern (`DC` L345) | Fits | Fan-out with a barrier |

Run one workflow per unit, not one per wave. A `BLOCKED` unit then returns alone while the other lanes go on, and the orchestrator integrates each unit as its notification arrives.

---

## 4. Constraints a plugin script must meet

| Constraint | Consequence for the plugins |
|---|---|
| Frontmatter `isolation: worktree` has no effect in a workflow [live] | The script passes `isolation: 'worktree'` for `dev-cycle:implementer`. Without it the agent starts in the main checkout, where `implementer.md` L31–37 tells it to report `BLOCKED` |
| A script cannot read files | `spec-reviewer.md` L106 returns only a path, and so does the quality reviewer. With a `schema` the spec reviewer returned `{verdict: 'PASS', path}` and still wrote its file; without one the quality reviewer returned a bare path, and the script could not see that its file said `Ready to merge: No` [live] |
| No agent can be continued. `SendMessage` answers `No transcript found for agent ID` [live] | `DC` L217, L259, and L281 have no equivalent; every fix and re-review starts from files, as `DC` L219 and L261 already allow for a lapsed agent |
| A kept worktree holds its branch | See the fix-cycle results below |
| `Date.now()` throws in a script | `${timestamp}` in `DC` L31–67 paths is resolved before launch and passed through `args` |
| A script writes no files | The launch and return lines of the delegation log (`AD` L118–140, `DC` L143) must come from the orchestrator before the run, and from `journal.jsonl`, the agents' `.meta.json`, and `<usage>` after it |
| A misspelled option or an invalid `effort` passes in silence [live] | Keep the script in the plugin, reviewed, instead of having the model write one per run |
| An agent's failure arrives as `null`, `""`, or a throw | Treat a missing verdict as unreviewed, never as a pass |
| Every prompt arrives framed as script output without user authority [live] | A prompt in the user's voice gains nothing. The manifesto plugin's `SCHEMA.md` L95 asks for that voice in dispatch prompts; the frame contradicts it |
| `SubagentStart` fires with `agent_type` `workflow-subagent`, or the custom type [live] | A `.manifestos.yaml` reaches default workflow agents only through a `workflow-subagent:` or `other:` key |
| The size guideline defaults to `medium`, under 10 agents [live] | It sits below `AD` L360's 5–15 agents, and it shapes scripts the model writes. State a count in the skill, or set `workflowSizeGuideline` |
| Eight agents ran at once on 4 CPUs [live] | Fan-outs above the cap queue; they do not fail |
| Workflows are off by default on Pro, and an administrator can turn them off | Each skill needs its `Agent` route as the fallback |

### A second implementer on the same branch

Every fix cycle meets this constraint, and the first implementer's worktree survives because it holds commits. The unmodified implementer was sent to the existing branch in two ways [live].

| Script | Result |
|---|---|
| `isolation: 'worktree'` | `BLOCKED`. `git switch` failed because the first worktree still held the branch. The agent also reported that git commands in the other worktree were refused to it |
| No `isolation`; the prompt names the first worktree | `DONE`. Both findings fixed in one commit each, in that worktree; the main checkout stayed clean |

`DC` L221 removes the lapsed worktree before the fresh launch. In a script, handing over the existing worktree is shorter: it needs no extra agent. The guard is weaker, however, because only the prompt then keeps the agent out of the main checkout.

---

## 5. The unit that ran

One script ran the unit `parse-amount`: `dev-cycle:implementer`, an agent that looked up the two SHAs, `dev-cycle:spec-reviewer`, and `dev-cycle:code-quality-reviewer` [live].

- The implementer loaded `dev-discipline:tdd`, committed twice, wrote its evidence file, and returned `DONE`.
- The spec reviewer wrote its file and returned `PASS`.
- The quality reviewer wrote `Ready to merge: No`, with one `[product]` and one `[structural]` finding, and returned the path alone. A script without a `schema` there would have stopped at an answer it could not read.
- A second script fixed both findings (§4).

The first run used 109,222 subagent tokens and 60 seconds of wall time; the main conversation received one notification. No matching run through the `Agent` tool was made, so the saving in tokens is unmeasured. No re-review of the fix ran either.

---

## 6. Plugin text that is wrong or incomplete once workflows are in use

| Where | Text now | Problem |
|---|---|---|
| `AD` L15–28 | Permits `Agent` launches | Silent on `Workflow`, which the model launches anyway |
| `AD` L118–140 | A return line with an agent id per launch | No id reaches the orchestrator |
| `AD` L453 | Agents can launch agents, up to three layers | False inside a workflow, where `Agent` is removed |
| `AD` L455 | The orchestrator is the only launch loop | A script is a second one |
| `DC` L61 | Every undefined agent launches through the `Agent` tool | Excludes `agent()` |
| `DC` L67 | Never take a verdict from a final message | Right for free text. A script can take one from nowhere but a validated `schema` return |
| `DC` L185 | Rely on the frontmatter for the worktree | False inside a workflow |
| `DC` L217, L259, L281 | Continue the warm agent | Impossible inside a workflow |
| `spec-reviewer.md` L106 and the quality reviewer | The path is the whole final message | Leaves a script nothing to branch on without a `schema` |
| `agent-conduct:check-back` | Names agents, commands, and external waits | Does not name a workflow run; the model invoked it after the launch even so [live] |

---

## 7. Decisions for the owner

1. **Who writes the script?** Shipping it in the plugin's `workflows/` folder is recommended. The model then calls it by name from the skill's instruction, which is opt-in enough [live], and the silent failures of §4 are caught once in review. The other way, a script written per run, is what happens today under `ultracode`.
2. **Is warm continuation worth more than the orchestrator's context?** Fix cycles are where the two collide. The middle way is a workflow that ends at the first open finding, with the fix cycle run through `Agent` and `SendMessage`. Its cost is one cold start, because the workflow's implementer cannot be continued.
3. **Does the delegation log keep its per-launch count?** `OE` rests variant choices on it. A workflow returns the figures per run and leaves the per-agent figures on disk, so an agent or a script outside the workflow must collect them.
4. **What should the skills say when `ultracode` is on?** Silence leaves the choice to the model, which chose `Workflow` in two sessions of two. A rule can name the workflow to launch, or name the steps that stay on `Agent`.

---

## 8. Not tested

- Whether a workflow costs fewer or more tokens than the same agents launched through `Agent`.
- A plugin-shipped script running dev-cycle's agents; the probe launched its scripts by path.
- The dev-cycle build phase under `ultracode`, and research-tree under `ultracode`.
- Several units running as parallel workflows, and their merges.
- Any of this in an interactive session, where approval prompts and usage-limit pauses apply.
