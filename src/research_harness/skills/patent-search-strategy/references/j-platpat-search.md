# J-PlatPat Search Notes

Scope: portable methodological guidance; verify operational details against current official sources.

## Search Purposes

- Prior-art search before filing: avoid wasting filing cost on known technology.
- R&D theme search: learn competitor/customer technical focus and identify development direction.
- Third-party rights search: avoid infringement risk before development, production, or sales.

## Number Search

Use number search when an application number, publication number, registration number, PCT number, or WO number is known.

Japanese examples:

- Application number: `特願2011-123456`
- Laid-open number: `特開2015-123456`
- Registration number: seven-digit patent number
- PCT international application: `PCT/JP2020/005100`
- International publication: `WO2021/123456`

For PCT cases, distinguish international-stage numbers from Japan national-phase numbers.

## Keyword Search

Common fields:

- Claims: keywords in exclusionary scope.
- Abstract: problem and effect keywords.
- Full text: available but often noisy.
- Applicant/right holder: company search.
- Inventor: person search.

Logical expression fields:

- `/TX`: full text, including title, abstract, claims, and specification.
- `/AB`: abstract.
- `/CL`: claims.
- `/IP`: IPC.
- `/FI`: FI classification.
- `/FT`: F-term.

J-PlatPat-style planning:

- Multiple terms in one row act like OR.
- Rows act like AND.
- In logical expression input, synonyms in a concept block are connected with `+`, different concept blocks with `*`, and blocks are wrapped in `[ ]`.
- Attach the field to each term or classification code, for example `term/TX`, `term/CL`, `B60W/IP`, or `G08G/IP`.
- Use single quotes for multi-word English phrases so the phrase is treated as one expression.
- Use date limits to reduce review burden.
- For infringement risk, prioritize applications filed within the last 20 years and granted patents, then review pending publications.
- For invalidating prior art, search before the target patent's filing date.

## Logical Expression Generation

When generating a copy-paste-ready formula, follow this order:

1. Restate the target technology as concept blocks: field/object, problem, means, component, effect, and use.
2. Generate Japanese, English, abbreviations, variants, and upper/lower terms for each block.
3. Search or infer candidate classifications from similar patents; label inferred classifications as tentative.
4. Compose a broad expression with `/TX` to maximize recall.
5. Compose a focused expression with `/CL`, `/AB`, `/IP`, `/FI`, or `/FT` to reduce noise.
6. Add a NOT block only after explaining the exclusion risk.
7. Provide iteration advice based on expected hit count and noise.

Template:

```text
[object-term1/TX+object-term2/TX+english-term/TX]
*
[problem-term1/TX+effect-term1/TX]
*
[means-term1/CL+component-term1/CL]
```

Classification-focused template:

```text
[ipc-code/IP+fi-code/FI]
*
[core-problem/TX+core-effect/TX]
*
[core-means/CL+core-component/CL]
```

If IPC is given in a broad form that needs J-PlatPat normalization, prefer the explicit subclass/group format when known, such as `A47G21/00/IP`. Do not guess detailed groups without marking them tentative.

## Proximity Search

Use proximity search when two or three terms must appear near each other to capture a technical phrase or relationship. Distinguish:

- Ordered proximity: term A before term B within a distance.
- Unordered proximity: terms appear within a distance in either order.

Because notation can vary by J-PlatPat screen and version, verify current help before finalizing proximity syntax for operational use.

## Pitfalls

- Synonyms, near-synonyms, upper/lower concepts, and abbreviations are the main omission risk.
- Japanese company/person names may have spaces or no spaces.
- Company names change through mergers, old names, and katakana variants.
- English-derived Japanese terms may vary by long vowel notation.
- One-letter alphabet terms and single symbols may be stop words.
- Kanji numerals and Arabic numerals may produce different results.
- NOT search can remove useful documents that merely mention the excluded term.
- One perfect expression rarely exists; review sample hits, then add OR terms, broaden classifications, tighten fields, or split the search.
