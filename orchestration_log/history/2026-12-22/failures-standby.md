# 2026-12-22 — failures

## A release stopped three other projects from launching, unsaid

What happened: On 2026-12-22 orchestration 6.1.0 and agent-conduct 1.11.1 went into the shared plugin folder. From then on `unharness` refused to launch harbormaster, embedding_finetuning_for_ecommerce, and taxonomy-mapper, whose compiled `.manifestos` files carry those skills, and nobody told them. The check of 2026-12-23T20:50 on peers 0.10.0 brought it to light.

Mechanism: The release steps named the compiled files of this repository alone. All logins share one plugin folder, so an update reaches each project that compiles the skill.

Correction: dev-lead, lead-alpha, harbormaster, and machine-setup were told on 2026-12-23T20:51. The rule `plugin-update-names-its-stale-projects` in conventions.md now makes the check a step of every update.
