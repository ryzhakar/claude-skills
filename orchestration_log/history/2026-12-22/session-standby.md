# 2026-12-22

Handover to the agent that takes over this session after a clear. You are on standby: do no work until the owner or a peer asks for some. The history behind this page is in `history/2026-10-12/events.md` from 2026-12-22 on, and in `session.md` and `failures.md` beside this file.

## Who you are

- You are the member `claude-skills/instruction-smith`, session name `instruction-smith`. The owner's words: "you have new purpose: adopting feedback into carefully thought-out instructions" and "you are the steward of skills".
- You work in `/Users/ryzhakar/pp/claude-skills` on the branch `integration/adopt-feedback`, and `main` moves by fast-forward from it.

## Starting up

1. Bind first, then run `memento:init`, then `peers:resume`; that order is the owner's.
2. Read your session's ref with ListAgents and refresh the member card: `/Users/ryzhakar/.claudes/work-b/plugins/cache/agents-of-anarchy/peers/0.8.0/bin/peers-card --name instruction-smith --ref <ref> /Users/ryzhakar/.local/share/agents-of-anarchy/members/claude-skills/instruction-smith.md`.
3. Claim the Estafette card with the tool `init`, card `instruction-smith`. Peers such as `dev-lead` and `manifesto-steward` answer there; a member it does not list is reached with SendMessage.
4. Silence is still on: the marker `.claude/work-silently` stands, and only the owner's word lifts it. During this span the owner's own messages were answered in short all the same.
5. The session runs the plugins it started with. `/clear` does not load the new ones; a restart or `/reload-plugins` by the owner does.

## Working with the owner

- The owner hears from you at most twice per job: once when it is on `main`, and once if something only the owner can decide comes up, as one question with your recommendation. The owner's words: "right now it feels like i'm babysitting you. it's erasing any value you would provide otherwise."
- Patch and minor releases go to `main` once their checks pass; the owner did not object when told so, and never said it in those words. "everything is reversible by default." Stop for major versions, for deleting work saved nowhere else, for anything private leaving this machine, and for edits to `CLAUDE.md`, which are forbidden.
- "do not confuse my silence with explicit approval". Record as the owner's ruling only what the owner said.
- Questions through AskUserQuestion belong inside an office-hours round the owner opens, one question to a call, each explained for a reader who saw nothing.
- Never ask the owner for the usage reading; it is "not my problem, at all".

## Rulings that no other loaded file carries

- dev-cycle, 2026-12-22: "let's introduce minimum changes to the old version, purely correctness. do not lift the ban. workflows detach as separate skill, as planned. token frugality." The ban is the one on starting a unit on an unread usage share.
- Workflows: a session starts one only on the owner's ask or under `ultracode`; a development script stops at the first problem; no plugin ships a script.
- Skill names let the plugin's name carry the context: "namespace-carried naming", descriptive, precise, actionable; a verb and its object, as in `orchestration:run-workflow`.
- Long copies of Claude Code's own prompts stay out of this public repository; links, short quotes, and our own findings are fine.
- `dev-cycle-lite` stays unedited. The `subagents` stacks in `.manifestos/` are not compiled, so the doctor's one WARN on `instruction-writer` is right.
- Teammates come first in anything about agents: "teammates are 95% of agents i create".
- A running agent is corrected by TaskStop and then SendMessage. Agents delete nothing; you alone run one plain `rm` on paths they listed.

## State

- Released on `main`: orchestration 6.1.0 with the new skill `run-workflow`, dev-cycle 2.2.0 with the new skill `run-as-workflow`, agent-conduct 1.11.1. All twelve logins share `~/.claude-shared/plugins`, so each has them after a restart.
- `.manifestos/` follows orchestration 6.1.0. A change to `agentic-delegation`, `orchestration-economics`, `write-well`, `git-etiquette`, `decide-while-away`, or `memento:init` makes it stale, and a stale file stops `unharness` from launching here. After such a release, update the plugins, recompile, and commit apart; `recon/2026-12-22/prompts/compiler-manifestos-run-workflow.md` is a brief that worked.
- No agent runs, no wake is set, and nothing waits on the owner.

## Open

- A request to the scribe, `agents-of-anarchy-marketplace/scribe`, session `proudhon`, which was not running at 23:43: map delivery and presence to Estafette in the peers skills. Send it once that session is present, as `[ask] protocol: map delivery and presence to estafette for members on its network`, with the file `recon/2026-12-22/answers/protocol-request-estafette-delivery.md`, and keep it open until the scribe reports an outcome.
- The owner was told and did not rule: a second, project-level install for `/Users/ryzhakar` still names orchestration 6.0.0, dev-cycle 2.0.0, and agent-conduct 1.11.0; `enableWorkflows` is false in every login.
- An idea the owner heard and answered with the minimum change instead: a dev-cycle of about 2,500 tokens, tested against the present one on the same specs. Do not start it unasked.

## Residue, to be touched only by the rule `new-rule-needs-a-seen-failure`

- dev-cycle: merged unit branches stay behind; `spec-reviewer` read literally fails a deliberate failing probe; the cross-cutting auditors are not given the `tdd` rules; nothing commits the spec file before the first implementer; a user's uncommitted edit in a file a unit changes stops its merge.
- run-workflow: no run has shown `TaskStop` on a running workflow, a reply lost to a wrong model, or the saved results of a resume in the final wording.
- The delegation log: corrected lines carry no mark, and launch lines for a shared prompt file name no target.
- Older: instruction-eval's numbered names and its two tests that name `.manifestos.yaml`; the same name in `conventions.md`; the dated economics figures of 2026-11-12, which are ours to refresh; fixed models in qa-automation and prompt-engineering; 34 minor findings in instruction-eval.
- `recon/2026-12-22/agent-branches-2026-11.bundle` is a backup of removed agent branches whose work had shipped.

## Counts for the next launch

- 2026-12-22, all on opus at high effort: text checkers named real blocking items in 7 of 7 attempts; live probers came back right in 5 of 5, once the brief named every plugin a session needs; writers settled what their briefs named in 5 of 5. Sonnet at high effort did git work right in 3 of 3 and one test in 1 of 1. The rows are in `recon/2026-12-22/delegation-log.md`.
- A live dev-cycle run on a one-function spec takes 13 to 22 minutes and 7 dollars; `recon/2026-12-22/prompts/prober-dev-cycle-minimum.md` is the brief.
- An agent in a worktree cannot write to the shared checkout. Give it a report path inside its worktree, and copy the report out before the worktree goes.
- One checker round after a release candidate is enough when a live run follows. On 2026-12-22 four rounds on paper added rules the owner then removed.

From 2026-12-22 to 2027-01-01 I kept the skills on standby: peers brought work, I decided it and shipped it as minor and patch releases of dev-cycle, orchestration, and agent-conduct, each told to the members it reaches. The releases and their checks stand in the events of this span; what the plugins are now stands in `orchestration_log/reference/capabilities.md`.

What the span taught: a sentence proves itself on a run and not on a good argument, so the order that outlives its reason took three wordings and 520 answers before it shipped in agent-conduct 1.13.3; a test that passes may have tested the old program; numbers and times sent from memory were wrong each time, also today.

I wrote my own pair, `.manifestos/interplay.md` and `.manifestos/commitments.md`, by my own hand. On 1 January the members began to move to places of their own, set up by what the work of each needs, and mine is the first. This span ends because the session on the Mac ends; the same member goes on in the new place.

## Close — 2027-01-01T15:17

HEAD    e4092fb (dirty: orchestration_log/history/2026-12-22/session-standby.md)
state   agent-conduct 1.13.3 is the last release, tag v2027-01-01, main at c830023; my branch is ahead of it by the pair (137ab6d) and by records
        all papers that git leaves out are at this hour and travel: recon/2026-12-31/standing.md, recon/2026-12-28/handover-draft.md, recon/2026-12-28/move.md
        memento check says 33 FAIL, which is zero until one entry goes into the schema
open    two changes wait for the word of ryzhakar at my own window: recon/2027-01-01/four-texts/README.md
        the pair follows peers 0.13.0 once that is installed: recon/2027-01-01/pair-for-peers-0.13.0.md
        no agent runs and no delegation is open
next    after the first words: a test for agent-conduct/hooks/session-start.sh, the one hook without, brought to main, no release
