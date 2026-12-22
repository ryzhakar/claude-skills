---
name: run-workflow
description: >
  Run several agents as one `Workflow` script: write it, launch it, log it, correct it, and resume it.
  "run a workflow", "use a workflow", "make this a workflow", or any other request by the user for a workflow; `ultracode` being on; or any turn about to call the `Workflow` tool.
---

<read-the-parent-first>
Read the `agentic-delegation` and `orchestration-economics` skills whole before any step below, and launch a workflow — one script that starts agents with `agent()` and returns one value — where the first's gate allows one; never launch one without both skills or outside that gate.

Follow `agentic-delegation` and `orchestration-economics` except where a sentence below replaces one of their rules; never carve an exception this skill does not name.
</read-the-parent-first>

<choose-the-agents-to-script>
Script every wave — several agents whose launches you decide together — that the gate allows, be it a fan-out, a map-reduce, or a chain of stages per item, with each later stage that code can start from the answers; never script an agent you expect to continue or one the user must answer.

End the script where the next step needs your judgement, the next phase taking its own workflow; never script past that step.

Keep every launch loop in yourself or in a script you write; never have a workflow's agent launch another, as Claude Code withholds `Agent` and `Workflow` from it.

Count the agents of one workflow as one step of your own at its end; never as one for each agent or report.

Count each follow-up to a workflow's agent as a fresh launch; never as the continuation of a warm agent.
</choose-the-agents-to-script>

<write-the-prompts>
Write every prompt file before the launch and point the call's prompt at it, adding a shared file's target and output path and what the run itself produced; never add more.

Have each prompt put the summary `agentic-delegation` orders at the end of the report file, the `schema` fields standing for the notification; never have the script return it.
</write-the-prompts>

<write-the-script>
Fix dates, stamps, and paths in `args` before the launch; never invent one in the script, which has no clock.

Pass `label` (the prompt file's name without `.md`, plus `:<target>` where agents share the file), `agentType` (`general-purpose` where no defined agent fits), `model`, and `effort` on every `agent()` call; never omit one.

Check the spelling of every option and `effort` value before the launch; never wait for an error, as Claude Code gives none for either.

Pass `isolation: 'worktree'` for each agent that needs its own worktree; never rely on its definition, whose `isolation` a workflow ignores.

Pass `schema` for every agent, its fields the verdict or status, the path of its file, and the paths it left behind; never branch on free text or a path alone.

Return what those fields hold and the label of each agent that returned nothing — `null`, `''`, or a throw; never return a report's text.
</write-the-script>

<launch-the-run>
Append, before the launch, a launch line for each agent the script may start, stage by stage, with the call's `agentType` as its agent type; never leave one out.

Give the script's agents that share a prompt file one variant; never two.

<never_do_this reason="option misspelled, free text branched on">

if ((await agent('Audit auth.ts.', { agent_type: 'general-purpose' })).includes('clean')) return 'pass'

</never_do_this>

<do_exactly_this>

... (3 launch-line appends.) ...

<invoke name="Workflow">
<parameter name="script">export const meta = { name: 'error-handling', description: 'Audit, then verify' }
const text = { type: 'string' }
const schema = { type: 'object', properties: { verdict: { enum: ['pass', 'fail'] }, path: text, leftBehind: { type: 'array', items: text } }, required: ['verdict', 'path', 'leftBehind'] }
const run = (label, added) => agent(`Read ${args.prompts}/${label.split(':')[0]}.md for instructions.\n${added}`,
  { label, agentType: 'general-purpose', model: '[model]', effort: '[effort]', schema })
  .catch(() => null).then(answer => answer || { missing: label })
const audits = await parallel(args.targets.map(t => () =>
  run(`${args.auditor}:${t.name}`, `Your target: ${t.file}\nWrite findings to ${t.report}`)))
const failed = args.targets.filter((t, i) => audits[i].verdict === 'fail').map(t => t.file)
const check = failed.length ? await run(args.verifier, `Your targets: ${failed}`) : null
return { audits, check }</parameter>
<parameter name="args">{ "prompts": "[prompts dir]", "auditor": "auditor-error-handling", "verifier": "verifier-error-handling", "targets": [two of { name, file, report }] }</parameter>
</invoke>

</do_exactly_this>

Take the run's ID, its task ID, its script's path, and its transcript directory, which holds `journal.jsonl`, from the launch's result; never guess one.

Invoke `agent-conduct:check-back` before ending a turn that leaves a workflow running, and look at the run as that skill orders, save for the list `resume-the-run` takes from the journal; never end the turn without it.
</launch-the-run>

<take-the-result>
Count an agent that returned nothing as unverified, and, unless the user told you they skipped it or a usage limit refused it, launch it and each later stage that lacked its answer through `Agent`; never pass it or drop it silently.

Launch each from the prompt file its script call named, and ask in the launch text for the `schema` fields and the summary in the final message; never write it another prompt file.

Resume, by `resume-the-run`, a run whose agents a usage limit refused; never launch them through `Agent`.

Look in the run's notification for the error of a wrong `model`, whose call returns `null`; never launch that agent again on the same name.

Append, at the end of the run and of each resume, one return line for every start the journal holds and the log lacks, with this command: `jq -r --arg t "$(date +%Y-%m-%dT%H:%M%z)" --rawfile log <log path> 'select(.type=="started" and (.agentId as $id | $log | contains($id) | not)) | "\($t) | returned | <prompts dir>/\(.label | split(":")[0]).md | \(.agentId)"' <transcript dir>/journal.jsonl >> <log path>`; never append a workflow's return line earlier or by another command.

Send that append alone where no other call remains to share its message; never leave it out.

Read a launch line that has no return line after that append as an unstarted agent or one whose saved result stood in; never remove the line.
</take-the-result>

<correct-the-run>
Stop a run that needs correcting with `TaskStop` on its task ID, fix its script or `args`, and resume it; never correct it by `SendMessage`, which no workflow agent takes.

Use `Read` and `Edit` on your own workflow script; never on a product file.

Write each corrected prompt file to `prompts/<agent>-<slug>-<HHMMSS>.md`, its stamp read from `date -u +%H%M%S`, and name it in the script or `args`; never edit a prompt file in place.

Launch fresh from files where `agentic-delegation` would send a workflow's agent a `SendMessage`; never message that agent.
</correct-the-run>

<resume-the-run>
Resume a run by a `Workflow` call with `resumeFromRunId`, the whole `args`, corrected or not, and, as `scriptPath`, the script's path from the launch's result; never leave out `args`.

Pass the whole corrected script in `script`, in place of `scriptPath`, where Claude Code refuses that path; never send the refused path again.

Where Claude Code refuses a resume because the stopped run's agents still run, send it again once they exit; never start a new run instead.

List before each resume which agents have finished, in starting order, with this command: `jq -rs '(map(select(.type=="result").agentId)) as $done | .[] | select(.type=="started") | "\(.label) \(if (.agentId | IN($done[])) then "finished" else "unfinished" end)"' <transcript dir>/journal.jsonl`; never look at the journal's contents another way.

Take the last line of a label that the list repeats; never an earlier one.

Expect the run's saved results to stand in for every finished agent ahead of the first `agent()` call that is unfinished or that the correction edits, moves, adds, or removes, and every call from there on to run again; never count on the saved result of a finished agent behind that call.

Expect a call that a usage limit refused to run again and the finished agents behind it usually to stay saved; never take that for certain.

Append before the resume enough launch lines that each prompt file has one awaiting its start for every agent the resume will or may run from it; never one for an agent whose saved result is sure to stand in.
</resume-the-run>
