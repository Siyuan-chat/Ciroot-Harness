# Workbook workflow

## Standard layout

For the established MOF CA workbooks:

- `A:M`: source/search data — protected.
- `N`:担当/assignee — protected.
- `O:AF`: manual review fields — editable only for the target担当.
- `AG`: SDI month — protected.

Auto-detect equivalent headers when the workbook varies. Do not assume column positions silently if required headers differ.

## History matching

Run:

```powershell
python scripts/find_historical_matches.py <target.xlsx> <CA-history-folder> --assignee <担当> --output <matches.json>
```

Review matches in priority order: exact application, exact publication, then exact title. Ignore blank historical judgments. When multiple completed records conflict, prefer the most recent record with substantive notes or user feedback and describe the conflict.

## Evidence and PDF handling

Use workbook title/abstract/claims as primary evidence. For ambiguity or important/high-risk cases, download linked PDFs with `scripts/download_patent_pdfs_from_xlsx.py`; use a dry run first. Reject HTML/login pages masquerading as PDFs. If a PDF is unavailable but the workbook contains sufficient claims, decide conservatively and note the missing source only when it affects confidence.

## Safe writing

Create explicit patch JSON with Excel column letters. Start from the original workbook and write only target rows in `O:AF`.

```powershell
python scripts/patch_mof_sdi_xlsx.py <source.xlsx> <patch.json> <output.xlsx> --assignee <担当>
python scripts/validate_mof_sdi_xlsx.py <output.xlsx> --source <source.xlsx> --assignee <担当>
```

The patcher preserves worksheet XML, styles, hyperlinks, and data validations. Never use a rebuilt/exported workbook when that would drop dropdowns.

## Completion checks

- Every target row has a judgment or is explicitly unresolved.
- No non-target row changed.
- `A:M`, `N`, and `AG` are unchanged.
- Dropdown values and MOF markers are valid.
- `Q=○` always has `R`; otherwise `R` is blank.
- Non-noise classification is supported by evidence.
- Formula-error scan is clean.
- Every sheet receives a visual pass.
- Output is a new reviewed/rejudged copy unless overwrite was explicitly requested.
