# MOF CA 判定标准

## Evidence priority

Use evidence in this order:

1. User feedback and explicit current project context.
2. Completed judgment for the same application/publication.
3. Same patent family or substantially identical claims.
4. Analogous CA cases with an explained factual similarity.
5. Title, abstract, claims, PDF, and prosecution/status information.

An exact precedent is an anchor, not an immutable command. Claim amendment or a newly disclosed business overlap can justify a different result, but document why.

## Judgment labels

### `×ノイズ`

Use when there is no real MOF/PCP/porous coordination framework. Generic phrases such as 有機無機, 有機マトリックス, 金属錯体, 多孔質材料, organometallic precursor, perovskite, zeolite, resin composite, or metal-organic compound are insufficient by themselves.

Ordinarily fill only review date, judgment, and a concise noise reason. Do not fill patent type, use, formula, or MOF markers without actual MOF evidence.

### `□参考`

Use when MOF is real but peripheral or outside current risk:

- an optional adsorbent, carrier, support, additive, or material among many candidates;
- present only in a dependent claim while the independent claim is an apparatus/system or non-MOF material;
- a specific MOF use with no demonstrated overlap with current development;
- a direct MOF case already classified as reference in the CA history.

Do not mark important merely because MOF is named. Leave composition blank when the claimed MOF structure is not specifically defined.

### `☆今後注意(参考特許：今は関係ないが我々が方針転換時に引っかかる可能性ある技術)`

Use for a genuine MOF material, process, or use that is not on the current route but could matter after a plausible direction change. State the future condition, such as manufacturing UiO-66, applying a hydrophobic treatment, or adopting a new support/use.

### `★注目技術(皆さんに紹介したいもの)`

Use for technically notable or share-worthy work without a present need for risk monitoring. Novelty or interest alone does not imply `重要特許`.

### `○ウォッチ必要(関係があるもので、要監視)`

Use only when the claims have a concrete connection to current work, for example:

- overlap with a current MOF material, synthesis route, composite, membrane, or application;
- a current customer/product use;
- similarity to an internal patent or development concept;
- claim breadth that may cover the present route and whose prosecution should be monitored.

The note must identify the overlap. “MOF is directly claimed” alone is usually not enough.

### `●要対策`

Use when current work may be directly covered and an action is warranted, such as claim mapping, information submission, invalidity search, design-around, or a dedicated review meeting. State the proposed action and the factual basis.

### `？要確認(判断つかないもの)`

Use only when ambiguity is material and cannot be resolved from available claims/PDF/history. State what evidence is missing. Do not use it as a substitute for ordinary conservative judgment.

### `-自社特許`

Use only when the applicant/rights holder is confirmed as the user's own company under the applicable CA convention.

## Important-patent flag

`Q 重要特許=○` is separate from the judgment label. Use it only when the patent is strategically important because of current business/technical overlap, meaningful claim breadth, a key competitor/customer, or a core material/application. `R` is mandatory when `Q=○` and blank otherwise.

Do not mark important for optional MOF candidates, generic or structurally undefined MOF references, future-direction cases without current overlap, or a specific MOF name by itself.

## Classification fields

- `S 特許種別`: classify what the claims cover, not merely what the description discusses.
- `T 用途`: use the workbook's exact dropdown term. Use `その他` when the invention has no listed application class.
- `U`: add concise application nuance.
- `V:AB`: mark named frameworks only when supported. Cu-BTC supports `HKUST-1`; CPO-27 supports `MOF-74`.
- `AC 限定なし`: mark when claims broadly cover MOF/PCP without a listed named framework. An optional generic MOF candidate may still receive this marker if the claim explicitly lists MOF.
- `AD 組成式`: include only explicit and useful composition/formula information. Leave blank for an unspecified optional MOF.
- `AE`: mark other named MOFs/coordination frameworks not covered by the listed columns.
- `AF`: record the decisive evidence, historical precedent, uncertainty, family relationship, or noise reason.

## Calibration examples

- Apparatus independent claim plus Cu-BTC/HKUST-1 detector only in a dependent claim, with no current business overlap: normally `□参考`, not automatically important.
- Exact historical record of a UiO-66 manufacturing patent classified as future-direction risk: retain `☆今後注意` unless the company has begun that manufacturing route.
- CO2 adsorbent whose principal structure is non-MOF and whose MOF form is one alternative: normally `□参考`.
- Direct MOF composition or manufacturing claim that maps to a current internal material/process: `○ウォッチ必要` or `●要対策` depending on the required action.
