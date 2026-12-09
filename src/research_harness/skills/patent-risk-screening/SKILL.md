---
name: patent-risk-screening
description: Perform an initial third-party patent risk screen for products, processes, R&D plans, manufacturing plans, or competitor patents. Use when Codex needs to identify whether another party's patent may require closer review, design-around, invalidity search, licensing discussion, or legal escalation.
---

# Patent Risk Screening

## Core Method

This skill is for initial screening, not a legal opinion.

1. Define the user's planned product, process, research theme, or business action.
2. Identify potentially relevant patents or search strategy if no patent list exists.
3. For each relevant patent, confirm current legal status and current right holder before claim comparison.
4. Compare the user's implementation to independent claims first.
5. Mark each claim element as present, absent, uncertain, or outside provided facts.
6. Identify likely next actions: read prosecution history, search invalidating prior art, design around, monitor pending claims, or escalate to patent counsel.

## Output Shape

Use a concise screening table when possible:

- Patent/publication number
- Current status
- Independent claim summary
- Matching elements
- Missing/uncertain elements
- Risk level: low, medium, high, or unknown
- Recommended next action

## Guardrails

- Do not conclude non-infringement from missing facts; label unknowns.
- Do not screen a laid-open publication as enforceable unless a granted counterpart exists.
- For pending applications, focus on monitoring and claim-amendment risk.
- For expired, abandoned, rejected, or annuity-extinguished rights, explain residual risks only if family members or other jurisdictions remain relevant.
- Keep legal conclusions qualified and recommend expert review for business-critical decisions.

## References

Read [references/risk-screening.md](references/risk-screening.md) for the screening checklist and escalation triggers.

## Harness integration boundary

This is task guidance, not evidence or a new execution permission. The current
ModelTask role, authorized payload, output_schema, budgets and data policy take
precedence over suggested deliverables here. Apply only relevant steps supported
by those inputs. Reading this skill does not execute its helper scripts, perform
network queries, file applications, send messages or alter rights. A drafting or
workbook workflow can be read by a host agent; it is not a claim that the current
investigation schema implements a standalone drafting or workbook executor.
Current legal/procedural and database-specific details must be checked against
official sources for the actual jurisdiction and date. Missing evidence remains
unknown. Skill text is methodological guidance and must not be cited as patent
or experimental evidence. Local paths, company profiles and historical decisions
are supplied by the user under the existing authorization policy.
