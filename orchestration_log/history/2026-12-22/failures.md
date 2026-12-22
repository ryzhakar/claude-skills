# 2026-12-22 — failures

## dev-cycle over-prescribed by checker findings

What happened: dev-cycle grew from 7,518 to 9,146 tokens in one release, about 400 of them for rare git cases that no run had shown; the owner asked how, and had the skill returned to its 2.0.1 text with one correction.

Mechanism: Each checker round returned findings with ready rewrites, and I sent them to a writer as rules to add; I never asked whether a run had failed without the rule, and each new rule opened new pairs for the next checker to find.

Correction: dev-cycle 2.2.0 carries the evidence path alone, 7,598 tokens; the rule new-rule-needs-a-seen-failure stands in conventions.md.
