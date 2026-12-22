# Workflows: Implications for orchestration and dev-cycle

What dynamic workflows and `ultracode` change for the two plugins, for the owner redesigning them. The runtime itself is described in `workflows-reference.md`; the prompts behind `ultracode` are in `ultracode-evidence.md`.

Pinned to orchestration 6.0.1, dev-cycle 2.0.1, and Claude Code v2.1.355. Line numbers point into those plugin versions. **[live]** marks what a run on 2026-12-22 showed; the runs used a toy repository, and most ran once. Everything unmarked follows from the plugin text or the reference. Recommendations are named as such.

Short names below: `AD` is `orchestration/skills/agentic-delegation/SKILL.md`, `RT` is `orchestration/skills/research-tree/SKILL.md`, `OE` is `orchestration/skills/orchestration-economics/SKILL.md`, and `DC` is `dev-cycle/skills/dev-cycle/SKILL.md`.

---

## 1. Summary

1. **`ultracode` already changes what orchestration does.** With it on, the same `/orchestration:agentic-delegation` request ended in a `Workflow` launch instead of `Agent` launches [live]. The skill has no rule for that tool.
2. **dev-cycle's agents run in a workflow unchanged, if the script supplies the worktree.** One script took a unit through the implementer and both reviewers [live].
3. **The gain is fewer steps for the orchestrator.** Four agents returned in one notification [live]; launched through `Agent`, each sends its own. The context saved is unmeasured, and it depends on how little the script returns.
4. **The price is warm continuation.** `SendMessage` is refused by a workflow agent, running or finished [live], and both plugins prefer continuing a warm agent to launching a fresh one.
5. **Taken from it:** under `ultracode` or on the user's ask, orchestration's waves, a dev-cycle unit's first attempt, and the checks of its integrated branch run as workflows; interviews, judgments, fixes, and routing stay in the conversation; the `Agent` route stays for every other session (§7).

---

## 2. What the plugins do today under `ultracode`

Every session was headless, on the Opus tier, and stopped at its first launch [live]. `--effort ultracode` also raises effort to `xhigh`; the rows separate the two, and the choice follows `ultracode`, not effort.

| Request | `ultracode` | First launch |
|---|---|---|
| `/orchestration:agentic-delegation` + review four modules, `xhigh` effort | on | `Workflow`, 2 sessions of 2 |
| The same, `high` effort | on | `Workflow`, 1 of 1 |
| The same, `xhigh` effort | off | `Agent`, 2 of 2 |
| The same, `high` effort | off | `Agent`, 1 of 1 |
| The same review without the skill, `xhigh` effort | on | `Workflow`, 1 of 1 |
| `/dev-cycle:dev-cycle` + build a two-part spec, `xhigh` effort | on | Two `Agent` launches, a scout and a meter, 1 of 1 |

Under orchestration, the model kept the skill's habits around the new tool. It wrote prompt files, appended one launch line per planned agent to the delegation log, and passed `model` and `effort` on every `agent()` call. It then put the wave into one script.

Three rules do not survive the move:

- **`AD` L13–28 permits only `Agent` launches.** The `Workflow` call falls outside the Permitted column, and the instruction to hold every Forbidden entry does not name it.
- **`AD` L118–140 logs an agent id for each launch.** The launch returns a run id and no agent ids. Those stand in the run's `journal.jsonl`, so the return lines can be written only from that file.
- **`AD` L32 and L385 continue agents by `SendMessage`.** A workflow agent takes no messages (§4).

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
| Mid-flight correction (`AD` L383–387) | Stays | A running workflow agent can be stopped by its id, not redirected [live, for the refusal] |
| Resolver and spot checks (`AD` L477–479) | Fits | An extra stage of the same script |

Split a research tree into one workflow per phase, not one for the whole tree. The gate between phases is where the orchestrator earns its place, and a script cannot return for a decision and then go on.

### dev-cycle

| Step | Fit | Why |
|---|---|---|
| Spec interview (`DC` L93–101) | Stays | No workflow agent can ask the user |
| Plan, variant choice, usage share (`DC` L109, L141–145, L177–179) | Stays | Judged from counted history, before launch |
| Implement, spec review, quality review (`DC` L171, L243, L271) | Fits | Fixed order; each verdict is a short fixed phrase, which a `schema` carries back |
| Fix cycles, capped at three (`DC` L311–313) | Fits, with a loss | A loop counts to three without fail, but each fix starts cold (§4) |
| `NEEDS_CONTEXT`, `BLOCKED` (`DC` L211–213) | Stays | The run returns the report; the orchestrator routes it |
| `Risks for the lead` (`DC` L275) | Stays | Return the section's text through `schema`; judge it after the run |
| Integration, one unit at a time (`DC` L337) | Stays | Units finish in separate runs; one queue must order the merges |
| Three hypotheses (`DC` L327–331) | Fits | Fan-out plus a comparison |
| Cross-cutting review, one agent per concern (`DC` L345) | Fits | Fan-out with a barrier |

Run one workflow per unit, not one per wave. A `BLOCKED` unit then returns alone while the other lanes go on, and the orchestrator integrates each unit as its notification arrives.

---

## 4. Constraints a script must meet

| Constraint | Consequence for the plugins |
|---|---|
| Frontmatter `isolation: worktree` has no effect in a workflow [live] | The script passes `isolation: 'worktree'` for `dev-cycle:implementer`. Without it the agent starts in the main checkout, where `implementer.md` L31–37 tells it to report `BLOCKED` |
| A script cannot read files | `spec-reviewer.md` L106 returns only a path, and so does the quality reviewer. With a `schema` the spec reviewer returned `{verdict: 'PASS', path}` and still wrote its file; without one the quality reviewer returned a bare path, and the script could not see that its file said `Ready to merge: No` [live] |
| No agent can be continued. `SendMessage` answers a running one with `is still running in a workflow and takes no messages`, and a finished one with `No transcript found for agent ID` [live] | `DC` L217, L259, and L281 have no equivalent; every fix and re-review starts from files, as `DC` L219 and L261 already allow for a lapsed agent |
| A kept worktree holds its branch | See the fix-cycle results below |
| `Date.now()` throws in a script | `${timestamp}` in `DC` L31–67 paths is resolved before launch and passed through `args` |
| A resumed run accepts changed `args`, and answers an unchanged call from the cache even when the prompt file it points at was edited [live] | A corrected prompt file takes a new name; an edit in place changes nothing |
| A script writes no files | The launch and return lines of the delegation log (`AD` L118–140, `DC` L143) must come from the orchestrator before the run, and from `journal.jsonl`, the agents' `.meta.json`, and `<usage>` after it |
| A misspelled option or an invalid `effort` passes in silence [live] | The skill names every option a call must pass, since the model writes the script |
| An agent's failure arrives as `null`, `""`, or a throw | Treat a missing verdict as unreviewed, never as a pass |
| Every prompt arrives framed as script output without user authority [live] | A prompt in the user's voice gains nothing. The manifesto plugin's `SCHEMA.md` L95 asks for that voice in dispatch prompts; the frame contradicts it |
| `SubagentStart` fires with `agent_type` `workflow-subagent`, or the custom type [live] | A `.manifestos.yaml` reaches default workflow agents only through a key that matches `workflow-subagent`, whole or as its ending, or through `other:` |
| The size guideline defaults to `medium`, under 10 agents [live] | Its ceiling cuts into `AD` L360's 5–15 agents for exploration, and it shapes the scripts the model writes. State a count in the skill, or set `workflowSizeGuideline` |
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
- The quality reviewer wrote `Ready to merge: No`, with one `[product]` and one `[structural]` finding, and returned the path alone. The script passed no `schema` there and could not read the verdict.
- A second script fixed both findings (§4).

The first run used 109,222 subagent tokens and 60 seconds of wall time; the main conversation received one notification. No matching run through the `Agent` tool was made, so the saving in tokens is unmeasured. No re-review of the fix ran either.

### The revised skills, run live

The runs of 2026-12-22 on the text of §7, `ultracode` on unless said otherwise, each once, in toy repositories [live]:

| Request | What happened |
|---|---|
| Review four modules through `agentic-delegation` | One workflow, an auditor and a verifier. Launch lines stood before the run and return lines came from its journal after it |
| The same, `ultracode` off | `Agent` launches, as before the change |
| Build a two-function spec through `dev-cycle`, on the first draft of the text | One workflow took the unit through the implementer and both reviews, and `Agent` launches merged it. A second workflow checked the integrated branch and asked for a tidy-up, which fresh `Agent` launches made and reviewed. A usage limit cut the last checks; the resumed run repeated only the unfinished ones. Every test and both final reviews passed |
| Build a one-function spec through `dev-cycle`, the spec reviewer rigged to fail | The implementer returned `DONE_WITH_CONCERNS` and the script ended before any review. The fix, the review that failed, and the next fix ran through `Agent`, on the existing branch. Stopped by hand there |
| The example script of `agentic-delegation` | Ran on the real tool, and the logging command gave one line for each agent |

---

## 6. Plugin text that is wrong or incomplete once workflows are in use

| Where | Text now | Problem |
|---|---|---|
| `AD` L15–28 | Permits `Agent` launches | Silent on `Workflow`, which the model launches anyway |
| `AD` L118–140 | A return line with an agent id per launch | The launch returns a run id; agent ids come from `journal.jsonl` |
| `AD` L453 | Agents can launch agents, up to three layers | False inside a workflow, where `Agent` is removed |
| `AD` L455 | The orchestrator is the only launch loop | A script is a second one |
| `DC` L61 | Every undefined agent launches through the `Agent` tool | Excludes `agent()` |
| `DC` L67 | Never take a verdict from a final message | Right for a conversation. A script sees nothing but the return value; a validated `schema` is its reliable form |
| `DC` L185 | Rely on the frontmatter for the worktree | False inside a workflow |
| `DC` L217, L259, L281 | Continue the warm agent | Impossible inside a workflow |
| `spec-reviewer.md` L106 and the quality reviewer | The path is the whole final message | Leaves a script nothing to branch on without a `schema` |
| `agent-conduct:check-back` | Names agents, commands, and external waits | Does not name a workflow run; the model invoked it after the launch even so [live] |

---

## 7. Decisions

Ruled by the owner on 2026-12-22, or proposed to the owner that day and not objected to. The instruction text that carries them shipped after the versions this file is pinned to.

1. **Who writes the script?** The model, for each run; no plugin ships one — owner ruling. The skills carry the rules against the silent failures of §4.
2. **Is warm continuation worth more than the orchestrator's context?** Yes, once a finding is open. dev-cycle's script ends at the first result that is not a pass, and fixes run through `Agent` and `SendMessage`; the workflow's own agents count as lapsed. Proposed.
3. **Does the delegation log keep its per-launch count?** Yes. Launch lines are written before the run, and one `jq` append writes the return lines from `journal.jsonl` after it. Proposed.
4. **What do the skills say when `ultracode` is on?** `agentic-delegation` launches a workflow only then or on the user's ask, and names what stays on `Agent`. Proposed.

---

## 8. Not tested

- Whether a workflow costs fewer or more tokens than the same agents launched through `Agent`.
- research-tree under `ultracode`.
- The final wording of the two workflow sections in a whole session; the last edits came after the runs above and were checked by reading.
- Several units running as parallel workflows, and their merges.
- Any of this in an interactive session, where approval prompts and usage-limit pauses apply.
