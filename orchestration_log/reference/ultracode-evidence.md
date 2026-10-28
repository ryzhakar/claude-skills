# ultracode evidence

Source: Piebald-AI/claude-code-system-prompts @ 53c252d (2026-10-27), whose README stands at Claude Code v2.1.312. Matches: `grep -ri ultracode`. Each entry links a source and states in our words what it says; the texts stay in the mirror.

## [system-prompts/system-reminder-ultracode-enabled.md#L6](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/system-prompts/system-reminder-ultracode-enabled.md?plain=1#L6) (v2.1.248)

With ultracode on, the model is told to put completeness and correctness ahead of speed and spend, to run a workflow for any task of substance, and to work alone only on small talk and trivia.

## [system-prompts/tool-description-workflow.md#L11](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/system-prompts/tool-description-workflow.md?plain=1#L11) (v2.1.248)

The description restricts `Workflow` to an explicit request from the user, counts the keyword and the session setting as such requests, and illustrates a script whose review stage feeds a verification stage.

## [system-prompts/tool-description-workflow-lean-rewrite.md#L11](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/system-prompts/tool-description-workflow-lean-rewrite.md?plain=1#L11) (v2.1.301)

Its body matches the description above except in the keyword bullet, where a message from the system, not a system-reminder, confirms the keyword.

## [system-prompts/skill-workflow-authoring-reference.md#L29](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/system-prompts/skill-workflow-authoring-reference.md?plain=1#L29) (v2.1.265)

The reference makes a confirmed ultracode a standing opt-in, under which the model plans workflows by default, several in a row for phased work, and checks its findings adversarially, all within a long guide to writing scripts.

## [README.md#L774](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/README.md?plain=1#L774) (v2.1.312)

The index lists the reminder at 110 tokens and summarizes it as a push toward thoroughness and `Workflow` use.

## [CHANGELOG.md](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/CHANGELOG.md)

- [L1129](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/CHANGELOG.md?plain=1#L1129) (2.1.248): the detailed authoring material, ultracode guidance included, moved from the tool description into a new reference skill.
- [L1146](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/CHANGELOG.md?plain=1#L1146) (2.1.248): the shortened tool description and reminder kept the opt-in rule and one example and sent the model to that reference for the rest.
- [L2347](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/CHANGELOG.md?plain=1#L2347) (2.1.160): `ultracode` became the opt-in keyword, and a user's plain request for a workflow also began to count.
- [L2401](https://github.com/Piebald-AI/claude-code-system-prompts/blob/53c252d35963adced4ca68434c32da6f1cd5fff3/CHANGELOG.md?plain=1#L2401) (2.1.154): ultracode arrived as a standing opt-in, together with new rules for passing scripts and arguments.
