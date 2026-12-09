---
name: patent-search-strategy
description: Generate patent search strategies and J-PlatPat logical search expressions for prior-art searches, R&D theme searches, applicant/inventor searches, keyword searches, and copy-paste-ready query formulas. Use when Codex needs to reduce omissions by planning concepts, synonyms, classifications, fields, date limits, and iterative refinement.
---

# Patent Search Strategy

## Core Method

Plan searches from the purpose backward.

1. Classify the search purpose: prior art before filing, R&D theme exploration, competitor/customer trend research, or third-party rights check.
2. Choose the right search route: number search when a number is known; keyword search for technical terms, applicants, inventors, or themes.
3. Define the searchable document set and date range before writing keywords.
4. Break the technology into concept blocks: object/field, problem, core means, components/materials/processes, effect, and application.
5. Build each concept block with Japanese terms, English terms, abbreviations, spelling variants, upper/lower concepts, and near-synonyms.
6. For J-PlatPat logical expression input, connect synonyms with `+`, connect concept blocks with `*`, wrap blocks in `[ ]`, and attach fields such as `/TX`, `/AB`, `/CL`, `/IP`, `/FI`, and `/FT`.
7. Prefer claim scope, abstract, applicant/right holder, and inventor fields before relying on full text.
8. Add patent classifications when they reduce noise: IPC first, then FI/F-term when known. Normalize IPC candidates to J-PlatPat-friendly form when needed, such as `A47G21/00/IP`.
9. Review hit count and sample results; then broaden, narrow, or split the search.

## Output Shape

For a search request, provide:

- Search purpose and risk of omission
- Recommended database or tool
- Document/date filters
- Search field plan
- Keyword groups with synonym rationale
- Draft search formulas, including a copy-paste-ready J-PlatPat logical expression when requested
- Classification candidates and whether they are confirmed or tentative
- Review and iteration plan
- Known blind spots

## Logical Expression Recipe

When the user asks for a usable J-PlatPat formula, produce:

1. Concept table: concept, terms, field, rationale.
2. Broad expression: high recall, usually `/TX` plus key concept blocks.
3. Focused expression: combine `/CL`, `/AB`, `/IP`, `/FI`, or `/FT` to reduce noise.
4. Optional exclusion expression only when the excluded concept is clearly irrelevant.
5. Refinement instructions: what to add when results are too few, and what to narrow when noise is high.

Verify the current J-PlatPat help for the selected search screen before calling any draft formula operational. Candidate syntax:

```text
[concept-a-term1/TX+concept-a-term2/TX]
*
[concept-b-term1/CL+concept-b-term2/CL]
*
[classification/IP+classification/FI]
```

Use phrase quotes for multi-word English expressions. Use proximity search only when close co-occurrence matters, and explain that J-PlatPat proximity notation should be verified against the current help page.

## Guardrails

- Treat Google Patents and AI/concept search as supplementary unless the user asks otherwise.
- Avoid NOT searches unless the user can inspect what will be excluded.
- Do not assume company names are stable; include old names, mergers, spellings, spacing, and katakana variants when relevant.
- Flag that Japanese full-text search is generally more reliable from around 1993 onward, while older publications may have incomplete text coverage.
- Do not invent IPC/FI/F-term codes as facts. If a classification is inferred, label it tentative and recommend confirming it from similar known patents or the classification definition.
- Do not output only a single final formula unless the user explicitly asks for formula-only output; otherwise include the concept table and refinement plan.

## References

Read [references/j-platpat-search.md](references/j-platpat-search.md) for J-PlatPat-specific search rules and pitfalls.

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
