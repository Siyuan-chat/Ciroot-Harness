---
name: patent-status-history-check
description: Check patent legal status, prosecution history, examination documents, cited references, current right holder, annuity/payment status, oppositions, invalidation trials, divisions, and patent family information. Use when Codex needs to know whether a patent is pending, granted, expired, abandoned, transferred, or procedurally risky.
---

# Patent Status History Check

## Core Method

Never rely only on the publication front page for current legal status.

1. Start from a known application, publication, registration, PCT, or family number.
2. Confirm the current legal state in the prosecution/history information.
3. Confirm current right holder from the history or registration information, not only from the publication.
4. Check whether the right is granted, pending, rejected, deemed withdrawn, maintained, expired by term, or extinguished by annuity non-payment.
5. Inspect office actions, applicant arguments, amendments, cited references, and appeal/trial records when validity, scope, or risk matters.
6. Check family/OPD information when foreign counterparts may matter.

## Output Shape

Prefer this structure:

- Input identifier and matched case
- Current status
- Current right holder
- Important dates: filing, publication, registration, expiry, extinction if any
- Key prosecution events
- Cited references and office-action themes
- Family/foreign counterpart notes
- Practical implication and remaining checks

## Guardrails

- A publication's examination-request field reflects the situation at publication time; it may be stale.
- A publication's applicant/right holder may not be the current owner.
- Commercial databases may not expose all Japanese examination documents; use J-PlatPat for prosecution documents when available.
- State whether the conclusion is based on provided documents or requires live database verification.

## References

Read [references/status-history.md](references/status-history.md) for status labels and prosecution-history checklist.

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
