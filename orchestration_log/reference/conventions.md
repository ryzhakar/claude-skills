# Conventions

**Mutability:** living — a kernel enters when a rule is established and leaves when it is retired.
**Holds:** how to work in THIS project — commit discipline, forbidden patterns, code and data
anti-patterns, methodology, tooling rules — each as a kernel: the rule, a one-line why, the scope
it governs.
**Does not hold:** agent-harness and orchestration mechanics — dispatch, model tiers, worktrees,
return channels — which live in the orchestration skills; core-shape changes
(`architecture_log.md`); system description (`capabilities.md`).
**Convention:** one block per rule under the schema's headings. Name the files, commands, or directories the rule governs in `when`.

## commit & merge

### versions-live-in-plugin-json
when    touching a plugin version, or the frontmatter of any skill or agent: every `*/.claude-plugin/plugin.json`, every `SKILL.md` and agent `.md`
do      keep the version in `plugin.json` only; skill and agent frontmatter carry no version field
why     one file per plugin is the source of truth
ground  541a9d3, the commit of 2026-04-14 that recorded this rule

### commits-follow-conventional-format
when    writing any commit
do      use `type(scope): description`, type drawn from feat, fix, refactor, doc, test, chore, scope naming the plugin; ship the version bump in the same commit as the change it describes
why     a version always points at its content
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### atomic-commit-one-irreducible-scope
when    a commit touches more than one plugin, or crosses plugin and `orchestration_log` boundaries
do      commit one irreducible scope per commit; split a plugin's own files (skills, agents, hooks, `plugin.json`) from `orchestration_log/reference/*` into separate commits even when one task changed both
never   bundle scopes into one commit
ground  5bab4e2, the commit of 2026-09-18 that recorded the atomic-commit scope-splitting rule

### plugin-update-names-its-stale-projects
when    a new plugin version goes into the plugins folder a machine's logins share, by your hand or another's
do      run `just take-release` with every folder that holds projects there, or, for a plugin that is not ours, `uvx unharness@latest doctor` in each project that has `.manifestos/`, and tell each project's live member, in the same turn, which texts went stale; mend this repository's own files first
never   end a release on this repository's own files alone, or look with `unharness prompt` alone, which passes over the texts of subagents
why     every login shares that folder, and `unharness` refuses to launch a project whose compiled files are stale
ground  orchestration_log/history/2026-12-22/failures-standby.md, "A release stopped three other projects from launching, unsaid"

### release-goes-in-this-order
when    a change to a plugin is checked and ready for `main`
do      raise the version in the commit of its change; run `just readme`, `just check-readmes`, and `just hooks-test`; fast-forward `main`; bring `orchestration_log/reference/capabilities.md` to it; tag the head of `main` `v` and the date, with `-2` and on for a second one that day; install the tag into an empty login folder once; have `just take-release` run on each machine that lives on it; tell every member in one message what changed and what a start text has to mend
never   move a tag, or change a file of a plugin, its manifest included, under the version it had
why     a place that names a tag gets the same plugins a month later, and an installed copy takes no change that keeps its version
ground  orchestration_log/history/2026-12-22/events-standby.md, the lines of 2026-12-28, 20:21 and 22:34

## code

### hook-output-is-prose
when    writing `*/hooks/*.sh` and `*/hooks/templates/`
do      emit prose; shell scripts render parsed config into sentences
never   inject structured data: JSON, YAML fragments, labeled field lists
why     hooks inject into a model's context, and structured data activates parsing circuits instead of comprehension
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### hook-mandate-is-one-unconditional-command
when    writing `*/hooks/templates/*.txt`
do      make a hook mandate one unconditional command; leave branching to the receiving agent
never   put conditional logic in the injection
why     conditional logic becomes an escape hatch the orchestrator can decline to parse
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### one-artifact-path-tag-per-orchestrator-skill
when    writing a multi-skill plugin: `orchestration`, `dev-cycle`, `dev-cycle-lite`, `qa-automation`; `qa-orchestration` still carries the older table form
do      carry one artifact-path tag per orchestrator skill, as the canonical map: `<fix-the-artifact-paths>` in `dev-cycle`, prose and inline backticks inside, as `memento:skill-creation` admits nothing else in a tag
why     paths drift silently when they scatter across agent bodies, and a single greppable tag is the canonical map
ground  a7c57c7, the commit of 2026-10-05 that recorded the artifact-path tag convention

### constitution-stack-in-manifestos-yaml-grouped-form
when    configuring the repo root config `.manifestos.yaml`, this repo's constitution stack; full schema in `manifesto/SCHEMA.md`
do      use the grouped form: `you:` binds the orchestrator and `subagents:` binds by agent type; a flat list at root binds the orchestrator only
ground  fe26145, the commit of 2026-08-08 that recorded this rule

## measuring & quoting

### just-is-the-measurement-and-generation-surface
when    measuring tokens or regenerating READMEs; governs the repo root `justfile` and `generate.py`
do      count tokens with `just tokens FILE`; regenerate every README with `just readme` after any frontmatter or plugin-metadata change; `just check-readmes` fails on a stale one
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### fetch-claude-code-docs-as-markdown
when    running any doc-extraction wave over `code.claude.com/docs`
do      append `.md` to the docs URL
why     it returns the source instead of the JavaScript-rendered shell, so no browser or HTML parsing is needed
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### anchor-citations-from-a-heading-index
when    running any citation-rewrite wave
do      build the index once with an awk pass over the fetched `.md` files, then run the rewriter against the index
never   run the rewriter against the sources
why     the pass scales past a hundred citations without loading the corpus
ground  fe26145, the commit of 2026-08-08 that recorded this rule

## reviewing & tests

### instruction-text-built-against-two-blind-checkers
when    building any `*/skills/*/SKILL.md`, agent definition, or hook template
do      have one agent write; one checker audit the draft against its governing standard; one checker read the draft alone and follow it literally on a case it invents, counting every point that forces a guess; open each report with `PENDING` on line one, replaced by a bare integer as the final edit; cap rounds at four, then ship the draft and record its open findings as residue
never   let either checker see the other's report or the author's reasoning
why     a checker that knows the intent stops reading what the text says, and the PENDING line distinguishes a file that exists from a check that finished
ground  37d7a08, the commit of 2026-09-17 that recorded the adversarial authoring protocol

### settled-ruling-goes-in-the-checkers-prompt
when    dispatching any checker
do      put a settled ruling in the checker's prompt
never   filter the checker's output for it
why     filtering after the fact spends a checker to produce findings already known to be struck; checkers carrying the rulings inline returned counts up to eight times cleaner on the same file
ground  37d7a08, the commit of 2026-09-17 that recorded the adversarial authoring protocol

### change-lands-after-independent-verification
when    editing shipped instruction text, including one-word edits and edits made under an owner ruling
do      land the change only after an agent that did not produce it verifies it
why     on 2026-09-17 three agents each edited their own file correctly and the contradiction existed only between them, which no single-file check could reach
ground  37d7a08, the commit of 2026-09-17 that recorded the adversarial authoring protocol

## writing craft

### every-positive-directive-pairs-with-a-prohibition
when    authoring any skill or agent instruction
do      pair every positive directive with an explicit prohibition
never   say "use X" without saying "never use Y"
why     a skill that says "use X" without "never use Y" leaves a gap a loosely-prompted agent fills with its own invention
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### skill-files-use-xml-tags-for-structure
when    writing `*/skills/*/SKILL.md`
do      structure the file with XML tags named imperatively, `<launch_and_monitor>` not `<role>`; inside a tag use prose, inline backticks, and pairs of example blocks only
never   put a table or a list inside a tag, which `memento:skill-creation` refuses
why     Claude treats XML tags as hard scope delimiters where markdown headers are soft hints
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### prefer-claude-codes-native-vocabulary
when    writing skill and agent text
do      prefer native terms: launch over dispatch, agent over subagent, notification over completion summary, run in the background over blocking wait; retain terms with no native equivalent: model ladder, tier, ARRIVE/WORK/LEAVE
why     native terms are recognized faster than invented ones
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### new-rule-needs-a-seen-failure
when    correcting or extending a shipped skill or agent definition: every `*/skills/*/SKILL.md` and `*/agents/*.md`
do      add a rule where a run failed without it or where the text states something false, and change the words that stand before adding a sentence
never   turn a checker's finding into a rule because the checker reasoned its way to it; file it as residue
why     on 2026-12-22 some thirty such rules took dev-cycle from 7,518 to 9,146 tokens in one afternoon, and the owner had them removed
ground  owner ruling, 2026-12-22: "let's introduce minimum changes to the old version, purely correctness", "token frugality"; orchestration_log/reference/architecture_log.md, the entry on dev-cycle 2.2.0
except  a finding under which unreviewed or lost work passes unseen may earn one line without a run

### skill-creation-outranks-ethos
when    writing, condensing, or auditing any `*/skills/*/SKILL.md`, where `memento:skill-creation` and `ETHOS.md` or this file order different things
do      follow `memento:skill-creation`, and list the conflict, both lines quoted, as a matter of its own
never   settle such a conflict inside the work that met it, or excuse a breach of `memento:skill-creation` by `ETHOS.md`
why     the owner ranks the skill-writing rules first and holds that the ethos may be outdated
ground  owner ruling, 2026-12-24: "those are primary. the ethos could be outdated, behind those. separate thing to deal with. if there's conflict, that is."

## delegating agents

### guidance-is-authored-by-instruction-writer
when    producing any instruction file: skill definitions, agent definitions, hook templates
do      route it to `.claude/agents/instruction-writer.md`
never   route it to an implementer
why     instruction files shape downstream agent behavior rather than producing code
ground  fe26145, the commit of 2026-08-08 that recorded this rule

### binding-preambles-name-a-fallback-source
when    writing any agent dispatch preamble
do      pair the project-local manifesto clone (the `manifesto-repo` directory under `.claude`) with the raw GitHub URL as a required step
why     the clone can still be absent: a fresh dispatch outside any hooked session, a clone that failed offline
ground  fe26145, the commit of 2026-08-08 that recorded this rule

## owner

### owner-question-names-what-the-owner-recognizes
when    asking the owner any question; binds `memento:setup`, where the reader is a stranger to the system
do      name something the owner already recognizes: point at a file, a rule, or a sentence they made, and ask what should happen to it
never   carry internal vocabulary in a question
why     questions carrying internal vocabulary came back unparsed twice; the same questions rewritten to name a file the owner wrote were answered immediately
ground  37d7a08, the commit of 2026-09-17 that recorded the adversarial authoring protocol

### steward-ships-on-own-judgment
when    a session is the member claude-skills--instruction-smith, steward of the skills, and a peer brings work on a plugin, or a change to one is ready to release
do      take up the peer's work unasked by the owner, decide it as its manager, and ship it to main as a minor or patch release once its checks pass
never   ask the owner to approve such a release, or read this grant as approval of a major version, which CLAUDE.md leaves to the owner's explicit word
ground  owner ruling, 2026-12-22: "as a steward, you have full managerial ownership of the stuff you steward. you get to ship things as you see fit, according to who you are"
