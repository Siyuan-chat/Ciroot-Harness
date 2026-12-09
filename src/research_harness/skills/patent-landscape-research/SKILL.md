---
name: patent-landscape-research
description: Turn patent search results or patent sets into R&D-oriented patent maps showing applicants, timelines, technical problems, solution routes, applications, and strategic implications. Use when Codex needs to analyze competitor/customer trends, development themes, technology opportunities, or patent portfolios.
---

# Patent Landscape Research

## Core Method

Treat a patent set as evidence for technical and business direction, not as a list to summarize one by one.

1. Clarify the decision the landscape should support: theme selection, competitor monitoring, customer needs, partner search, application exploration, or white-space discussion.
2. Normalize the patent set by family where possible to avoid double-counting the same invention.
3. Extract for each patent: applicant/right holder, filing year, problem, solution route, effect, application/use, and status if relevant.
4. Group patents by problem, technology route, material/process/device category, application, applicant, and time period.
5. Interpret clusters with non-patent context when provided, such as market, customer, academic, or sales information.
6. Convert findings into R&D options and watch points.

## Output Shape

Prefer this structure:

- Scope and data caveats
- Applicant/player overview
- Timeline trend
- Problem/need clusters
- Solution-route clusters
- Application/use clusters
- Notable patents to read deeply
- R&D implications and next searches

## Guardrails

- Do not overinterpret small or biased result sets.
- Distinguish patent volume from technical importance.
- Flag when keyword-only searching may have omitted important documents.
- Mention when the analysis needs classification-based searching or expert review.

## References

Read [references/landscape-method.md](references/landscape-method.md) for the patent-map workflow.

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
