---
name: complete-mof-sdi-review
description: Coordinate an assigned MOF/PCP SDI workbook review, PDF matching, evidence extraction, protected-cell updates and validation using user-provided paths and criteria.
---

# Complete MOF SDI Review

## Required inputs and precedence

Use the user's workbook, assignee, optional PDF/history directories and output
path. Never assume a personal project directory or assignee. Use
[MOF judgment](../mof-ca-patent-judgment/SKILL.md) for substantive judgment and
[SDI fields](../fill-mof-patent-sdi/SKILL.md) for workbook mechanics. Current user
criteria and justified historical precedents take precedence over generic MOF
importance heuristics. Missing PDFs do not force an unknown judgment when the
available claims are sufficient; record material gaps.

## Workflow

1. Inspect actual sheet names, headers, dropdowns and assigned rows. The supported
   example layout has A:M source fields, N assignee, O:AF review fields and AG SDI
   month. Stop positional editing if the real layout differs; map headers first.
2. Preserve non-target rows and source cells. Find completed historical matches
   by application/publication before analogies; record conflicts or overrides.
3. Match PDFs first by publication, then application number. Normalize notation,
   retain the matched identity, and expose ambiguous matches rather than guessing.
4. If retrieval is authorized, inspect the download manifest and validate actual
   PDF bytes. Authentication HTML, missing files and parse failures remain gaps.
5. Read the claims and relevant examples, classify business overlap, fill only
   authorized cells and use exact workbook dropdown values. Q importance and P
   judgment are separate; R is filled only when Q is marked, ordinary notes in AF.
6. Patch a copy unless overwrite was requested. Use the existing helper scripts
   from the sibling MOF judgment resource. Reading this workflow never executes
   them automatically. A host with local file permission must run them explicitly.
7. Validate against the source and assignee; inspect the actual workbook in a
   spreadsheet renderer. Report target counts, changes, evidence gaps and whether
   the requested target state was verified.

## Helper resources

These are packaged source resources for an authorized host, not managed tool actions:

- [Historical matching](../mof-ca-patent-judgment/scripts/find_historical_matches.py)
- [PDF download](../mof-ca-patent-judgment/scripts/download_patent_pdfs_from_xlsx.py)
- [Preserving patcher](../mof-ca-patent-judgment/scripts/patch_mof_sdi_xlsx.py)
- [Workbook validator](../mof-ca-patent-judgment/scripts/validate_mof_sdi_xlsx.py)

Read each helper's `--help` before use. Pass explicit input/output paths and
`--assignee`; preserve dropdown validation, namespaces, styles and hyperlinks.
Validation failure or Excel repair is a failed deliverable, not a warning to ignore.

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
