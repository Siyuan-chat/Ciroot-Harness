---
name: fill-mof-patent-sdi
description: Guide for filling or explaining MOF/PCP patent SDI review workbooks, especially Japanese `.xlsx` sheets with columns such as 判定日, 判定, 重要特許, 特許種別, 用途, HKUST-1, MOF-303, UiO-66, ZIF-8, 組成式, and 備考. Use when Codex needs to match patent PDFs, extract evidence, summarize, review, classify, or fill manual judgment fields in MOF/PCP patent monitoring lists.
---

# MOF Patent SDI Filling

## Core Rule

Treat the workbook as a patent screening list. Preserve source/search fields unless the user explicitly asks to edit them, and fill only the manual review area.

For the supported example layout (confirm actual headers before editing):
- `A:M`: source patent data from the search/export. Do not rewrite.
- `N`:担当/assignee. Usually already populated.
- `O:AF`: manual review fields to fill.
- `AG`: SDI month, such as `2604`. Do not rewrite unless correcting metadata.

When the user specifies a 담당/assignee, edit only rows whose `N 担当タントウ` exactly matches that value. Do not change other assignees' rows. Prefer saving to a new output workbook instead of overwriting the source workbook.

Use the row's `発明の名称`, `要約`, and `請求の範囲（請求項１）` as the primary basis. Use `公報番号` or source documents only when the row is ambiguous or the user asks for deeper validation.

## PDF Matching

When corresponding patent PDFs are available, match them before filling the row:

1. Prefer matching by `D 公報番号`.
2. If no match is found, match by `B 出願番号`.
3. Normalize filename punctuation and separators when matching, but keep a record of the matched PDF path.
4. If no PDF matches, do not invent evidence. Record missing PDF evidence in `AF 備考ビコウ` when it affects the decision; sufficient workbook claims can support a bounded judgment.

Extract only evidence needed for classification:
- invention title,
- abstract or problem/solution summary,
- claim 1,
- named MOF/PCP/framework,
- use/application,
- formula or general composition,
- important examples or embodiments when they affect the judgment.

Prefer concise evidence notes, for example `請求項1にMOF-74を明記` or `要約は多孔質材料のみでMOF明記なし`.

## Row Workflow

1. Filter to the requested担当/assignee when one is specified.
2. Match the row to the corresponding PDF, if PDFs are available.
3. Read the title, abstract, claim 1, applicant, PF flag, and division information.
4. Decide whether the patent is in scope for MOF/PCP/coordination-framework monitoring.
5. Fill judgment fields first: `判定日`, `判定`, `重要特許`, and comment/reason.
6. Classify patent type and use.
7. Mark specific MOF framework columns only when the row text supports them.
8. Add formula/composition and notes when explicit or useful.

Keep wording short and consistent across rows. If the workbook or prior rows already use a controlled vocabulary, reuse it exactly.

## Manual Fields

Fill `O 判定日ハンテイビ` with the actual review date.

Fill `P 判定ハンテイ` from the workbook dropdown, not free text. Known values are:
- `●要対策`
- `○ウォッチ必要(関係があるもので、要監視)`
- `☆今後注意(参考特許：今は関係ないが我々が方針転換時に引っかかる可能性ある技術)`
- `★注目技術(皆さんに紹介したいもの)`
- `？要確認(判断つかないもの)`
- `□参考`
- `×ノイズ`
- `'-自社特許`

Fill `Q 重要特許ジュウヨウトッキョ` only when current business/technical overlap and claim evidence justify importance. A named MOF, grant, broad-sounding title or major applicant alone is insufficient. Use the current user criteria and completed historical decisions as described in [MOF judgment](../mof-ca-patent-judgment/SKILL.md); this skill owns field mechanics, not a competing importance rule. Leave non-important flags blank.

Fill `R 重要特許とした理由、コメント` only when `Q` is marked important. Do not put non-important or out-of-scope reasons in `R`; put them in `AF 備考ビコウ`.

Recommended `P 判定` mapping:
- MOF/PCP claims with concrete overlap with current work that need monitoring: `○ウォッチ必要(関係があるもので、要監視)`
- Relevant but secondary/background rows: `□参考`
- False positives/noise: `×ノイズ`
- Ambiguous rows: `？要確認(判断つかないもの)`
- High-priority action rows: `●要対策`

Fill `S 特許種別トッキョシュベツ` from the workbook dropdown, not free text. Known values are:
- `物質`
- `製法`
- `用途`
- `物質×用途`
- `物質×製法`
- `製法×用途`
- `物質×製法×用途`
- `その他`
- `？ 不明`

Fill `T 用途ヨウト` from the workbook dropdown, not free text. Known values are:
- `ガス分離（CO2、CH4、H2、炭化水素）`
- `ガス分離（その他）`
- `ガス貯蔵`
- `触媒（触媒、担体）`
- `溶液分離`
- `水の補足`
- `センシング`
- `不純物除去`
- `その他`
- `？　不明`

Fill `U 備考（用途）` only when the use needs nuance, such as a specific gas, device, target process, or uncertainty.

## MOF Framework Columns

For MOF marker columns, use the workbook dropdown circle `○` as the mark. Mark only when the text explicitly or strongly indicates the framework. `AD 組成式ソセイシキ` is not a marker column; use it for formula/composition text.

- `V HKUST-1`: fill `○` when HKUST-1 or Cu-BTC is named or clearly claimed.
- `W MOF-303`: fill `○` when MOF-303 is named.
- `X MOF-274`: fill `○` when MOF-274 is named.
- `Y UiO-66`: fill `○` when UiO-66 or related UiO framework is named.
- `Z MOF-74`: fill `○` when MOF-74/CPO-27 or equivalent is named.
- `AA ZIF-8`: fill `○` when ZIF-8 is named.
- `AB MIL-100Fe`: fill `○` when MIL-100(Fe) or clear iron MIL-100 is named.
- `AC 限定なしゲンテイ`: fill `○` when claims broadly cover MOF/PCP/coordination frameworks without limiting to a named framework.
- `AD 組成式ソセイシキ`: copy a clear formula or general formula from claim/abstract when present.
- `AE MOF（その他）タ`: fill `○` for other named MOFs or coordination frameworks not covered by `V:AB`.

Do not infer a specific framework from generic phrases like porous material, metal-organic material, ligand, or coordination compound unless the surrounding claim language supports a MOF/PCP classification.

## Notes

Use `AF 備考ビコウ` for review notes, including:
- false positive reason,
- same-family/division relationship,
- ambiguous terminology,
- source-check needed,
- notable applicant or competitor context.

Keep notes audit-friendly. A future reviewer should be able to understand the judgment from the row text and the note without rereading the entire patent.

## Common Decisions

Mark as likely in scope when the text mentions MOF, PCP, ZIF, UiO, MIL, HKUST, metal-organic framework, coordination framework, coordination polymer, or a clearly porous metal-ligand framework.

Mark as possibly out of scope when the hit is only about organometallic precursors, semiconductor metal-containing resists, generic porous supports, zeolites, activated carbon, silica, batteries, coatings, or electronic parts without a real MOF/PCP framework.

Use `？要確認(判断つかないもの)` when a claim uses broad wording such as porous material, metal complex, organic-inorganic hybrid, or linker/network in a way that could be MOF-related but is not clear from title/abstract/claim 1.

## Completion Check

Before finalizing a filled workbook:

- Confirm every row for the requested担当/assignee has been reviewed.
- Confirm rows for other assignees were not changed.
- List rows with no matching PDF.
- Confirm relevant/non-noise rows have dropdown-valid `S 特許種別` and `T 用途` when classification is needed.
- Confirm every `重要特許=○` row has a reason/comment in `R`.
- Confirm rows without `重要特許=○` have blank `R`; put other reasoning in `AF`.
- Confirm framework marks in `V:AC` and `AE` are supported by row text or PDF evidence.
- Confirm source columns `A:M` and `AG` remain unchanged unless the user explicitly asked for correction.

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
