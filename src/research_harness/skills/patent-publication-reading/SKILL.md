---
name: patent-publication-reading
description: Read and summarize patent publications, patent PDFs, claim sets, or patent text by extracting the invention problem, solution means, effect, claim structure, independent/dependent claims, and key technical points. Use when Codex needs to understand a Japanese patent publication or explain what a patent teaches.
---

# Patent Publication Reading

## Core Method

Read the publication structurally. Do not start by summarizing every paragraph.

1. Identify the publication type: laid-open publication for technical disclosure, or granted patent publication for exclusionary rights.
2. Extract the invention's three elements: problem, solution means, and effect.
3. Read the claims as the primary source for the solution means and exclusionary scope.
4. Separate independent claims from dependent claims. Determine dependencies from the actual claim text, not its number.
5. For mechanical or component inventions, inspect figure reference names after reading the problem and before finalizing the solution summary.
6. For chemical or material inventions, inspect table headings, graph axes, examples, and comparative examples after reading the problem and before finalizing the solution summary.
7. Output uncertainties explicitly when the provided text is incomplete.

## Output Shape

Prefer this structure:

- Publication identifier and type
- Problem to be solved
- Solution means
- Effect
- Independent claims
- Dependent claim limitations
- Important embodiments, examples, figures, or data
- Practical reading note: what to inspect next if risk or patentability matters

## Guardrails

- Do not treat the abstract alone as the invention.
- Do not treat a laid-open publication as a currently enforceable right.
- Do not make infringement or validity conclusions from publication reading alone; route those tasks to a risk or status workflow.
- Keep Japanese legal/technical terms when they carry meaning, and provide Chinese or English explanation as needed.

## References

Read [references/reading-method.md](references/reading-method.md) when the task needs the detailed reading checklist.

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
