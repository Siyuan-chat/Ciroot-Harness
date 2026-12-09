"""
Patch MOF/PCP SDI review values into a copy of an existing .xlsx while
preserving the original workbook package, styles, relationships, namespaces,
and Excel data validations.

Safety defaults:
- patch only columns O:AF;
- optionally require every patched row to match --assignee in N/担当タントウ;
- auto-detect the main worksheet by headers when sheet is omitted or "auto";
- insert missing blank cells instead of failing when Excel omitted them from XML.

Input JSON format:
{
  "sheet": "auto",
  "rows": [
    {
      "excel_row": 20,
      "values": {
        "O": 46167,
        "P": "×ノイズ",
        "Q": "",
        "R": "",
        "S": "",
        "...": ""
      }
    }
  ]
}
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape


MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
OD_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REQUIRED_HEADERS = {"No.", "出願番号", "公報番号", "担当タントウ"}
INVALID_XML_TEXT_RE = re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F]")


def qname(ns: str, tag: str) -> str:
    return f"{{{ns}}}{tag}"


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass


def col_to_index(col: str) -> int:
    index = 0
    for char in col:
        index = index * 26 + (ord(char.upper()) - ord("A") + 1)
    return index


def index_to_col(index: int) -> str:
    chars = []
    while index:
        index, rem = divmod(index - 1, 26)
        chars.append(chr(ord("A") + rem))
    return "".join(reversed(chars))


def columns_between(start: str, end: str) -> set[str]:
    return {index_to_col(i) for i in range(col_to_index(start), col_to_index(end) + 1)}


ALLOWED_PATCH_COLUMNS = columns_between("O", "AF")


def col_from_ref(ref: str) -> str:
    match = re.match(r"[A-Z]+", ref or "")
    if not match:
        raise ValueError(f"Invalid cell reference: {ref}")
    return match.group(0)


def row_from_ref(ref: str) -> int:
    match = re.search(r"\d+", ref or "")
    if not match:
        raise ValueError(f"Invalid cell reference: {ref}")
    return int(match.group(0))


def load_shared_strings(zf: zipfile.ZipFile) -> list[str]:
    try:
        root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    except KeyError:
        return []
    values: list[str] = []
    for si in root.findall(qname(MAIN_NS, "si")):
        values.append("".join(t.text or "" for t in si.iter(qname(MAIN_NS, "t"))))
    return values


def cell_value(cell: ET.Element, shared_strings: list[str]) -> str:
    cell_type = cell.get("t")
    if cell_type == "s":
        v = cell.find(qname(MAIN_NS, "v"))
        if v is None or v.text is None:
            return ""
        index = int(v.text)
        return shared_strings[index] if index < len(shared_strings) else ""
    if cell_type == "inlineStr":
        return "".join(t.text or "" for t in cell.iter(qname(MAIN_NS, "t")))
    v = cell.find(qname(MAIN_NS, "v"))
    return "" if v is None or v.text is None else v.text


def read_sheet_rows(zf: zipfile.ZipFile, sheet_xml: str) -> dict[int, dict[str, str]]:
    shared_strings = load_shared_strings(zf)
    root = ET.fromstring(zf.read(sheet_xml))
    rows: dict[int, dict[str, str]] = {}
    sheet_data = root.find(qname(MAIN_NS, "sheetData"))
    if sheet_data is None:
        return rows
    for row in sheet_data.findall(qname(MAIN_NS, "row")):
        row_no = int(row.get("r"))
        values: dict[str, str] = {}
        for cell in row.findall(qname(MAIN_NS, "c")):
            ref = cell.get("r")
            if ref:
                values[col_from_ref(ref)] = cell_value(cell, shared_strings)
        rows[row_no] = values
    return rows


def workbook_sheet_paths(zf: zipfile.ZipFile) -> list[tuple[str, str]]:
    try:
        workbook = ET.fromstring(zf.read("xl/workbook.xml"))
        rel_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    except KeyError:
        return [(name, name) for name in sorted(zf.namelist()) if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", name)]

    rels = {
        rel.get("Id"): rel.get("Target")
        for rel in rel_root.findall(qname(REL_NS, "Relationship"))
        if rel.get("Target")
    }
    rid_key = qname(OD_REL_NS, "id")
    result: list[tuple[str, str]] = []
    for sheet in workbook.findall(f".//{qname(MAIN_NS, 'sheet')}"):
        name = sheet.get("name") or ""
        target = rels.get(sheet.get(rid_key))
        if not target:
            continue
        if target.startswith("/"):
            path = target.lstrip("/")
        elif target.startswith("xl/"):
            path = target
        else:
            path = f"xl/{target}"
        result.append((name, path.replace("\\", "/")))
    return result


def resolve_sheet_xml(zf: zipfile.ZipFile, requested: str | None) -> str:
    requested = requested or "auto"
    sheet_paths = workbook_sheet_paths(zf)
    path_by_name = {name: path for name, path in sheet_paths}
    all_paths = [path for _, path in sheet_paths]

    if requested != "auto":
        if requested in path_by_name:
            return path_by_name[requested]
        path = requested.lstrip("/").replace("\\", "/")
        if path in zf.namelist():
            return path
        if f"xl/worksheets/{path}" in zf.namelist():
            return f"xl/worksheets/{path}"
        raise ValueError(f"Worksheet not found: {requested}")

    for path in all_paths:
        try:
            rows = read_sheet_rows(zf, path)
        except Exception:
            continue
        header_values = set(rows.get(1, {}).values())
        if REQUIRED_HEADERS.issubset(header_values):
            return path
    raise ValueError("Could not auto-detect main worksheet by required headers")


def normalize_patch_rows(patch_spec: dict, source_rows: dict[int, dict[str, str]], assignee: str | None) -> list[dict]:
    header = source_rows.get(1, {})
    header_to_col = {value: col for col, value in header.items()}
    assignee_col = header_to_col.get("担当タントウ", "N")
    normalized_rows: list[dict] = []
    errors: list[str] = []

    for item in patch_spec.get("rows", []):
        excel_row = int(item["excel_row"])
        row_values = source_rows.get(excel_row)
        if row_values is None:
            errors.append(f"Row {excel_row} does not exist in source worksheet")
            continue
        if assignee is not None and row_values.get(assignee_col, "") != assignee:
            errors.append(
                f"Row {excel_row} is assigned to {row_values.get(assignee_col, '')!r}, not {assignee!r}"
            )

        values = {}
        for raw_col, value in (item.get("values") or {}).items():
            col = str(raw_col).upper()
            if col not in ALLOWED_PATCH_COLUMNS:
                errors.append(f"Row {excel_row} attempts to patch protected column {col}; allowed range is O:AF")
                continue
            values[col] = value
        normalized_rows.append({"excel_row": excel_row, "values": values})

    if errors:
        raise ValueError("Patch safety check failed:\n" + "\n".join(f"- {error}" for error in errors))
    return normalized_rows


def _strip_attr(attrs: str, attr_name: str) -> str:
    attrs = re.sub(rf'\s{re.escape(attr_name)}="[^"]*"', "", attrs)
    attrs = re.sub(r"\s+", " ", attrs).rstrip()
    return attrs


def _clean_text(value) -> str:
    return INVALID_XML_TEXT_RE.sub("", str(value))


def _cell_xml(ref: str, attrs: str, value) -> str:
    attrs = _strip_attr(attrs, "t")
    if value in ("", None):
        return f'<c r="{ref}"{attrs}/>'
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return f'<c r="{ref}"{attrs}><v>{value}</v></c>'
    text = escape(_clean_text(value), {'"': "&quot;"})
    space = ' xml:space="preserve"' if _clean_text(value).strip() != _clean_text(value) else ""
    return f'<c r="{ref}"{attrs} t="inlineStr"><is><t{space}>{text}</t></is></c>'


def _insert_cell(sheet_xml: str, ref: str, value) -> str:
    row_no = row_from_ref(ref)
    target_col_index = col_to_index(col_from_ref(ref))
    row_pattern = re.compile(rf'(<row\b(?=[^>]*\br="{row_no}")[^>]*>)(?P<body>.*?)(</row>)', re.DOTALL)
    row_match = row_pattern.search(sheet_xml)
    if not row_match:
        raise ValueError(f"Row {row_no} not found in source worksheet")

    body = row_match.group("body")
    cell_pattern = re.compile(r'<c r="([A-Z]+)\d+"[^>]*(?:>.*?</c>|/>)', re.DOTALL)
    insert_at = 0
    for cell_match in cell_pattern.finditer(body):
        current_index = col_to_index(cell_match.group(1))
        if current_index < target_col_index:
            insert_at = cell_match.end()
            continue
        break

    new_body = body[:insert_at] + _cell_xml(ref, "", value) + body[insert_at:]
    replacement = row_match.group(1) + new_body + row_match.group(3)
    return sheet_xml[: row_match.start()] + replacement + sheet_xml[row_match.end() :]


def _replace_cell(sheet_xml: str, ref: str, value) -> str:
    pattern = re.compile(
        rf'<c r="{re.escape(ref)}"(?P<attrs_empty>[^>/]*)/>|<c r="{re.escape(ref)}"(?P<attrs>[^>/]*)>.*?</c>',
        re.DOTALL,
    )
    match = pattern.search(sheet_xml)
    if not match:
        return _insert_cell(sheet_xml, ref, value)
    attrs = match.group("attrs") if match.group("attrs") is not None else match.group("attrs_empty")
    replacement = _cell_xml(ref, attrs or "", value)
    return sheet_xml[: match.start()] + replacement + sheet_xml[match.end() :]


def patch_sheet(sheet_xml: str, rows: list[dict]) -> str:
    for row in rows:
        excel_row = int(row["excel_row"])
        for col, value in row["values"].items():
            sheet_xml = _replace_cell(sheet_xml, f"{col}{excel_row}", value)
    return sheet_xml


def patch_xlsx(source: Path, output: Path, patch_spec: dict, assignee: str | None) -> str:
    requested_sheet = patch_spec.get("sheet", "auto")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(source, "r") as zin:
        worksheet_name = resolve_sheet_xml(zin, requested_sheet)
        source_rows = read_sheet_rows(zin, worksheet_name)
        patch_rows = normalize_patch_rows(patch_spec, source_rows, assignee)
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == worksheet_name:
                    data = patch_sheet(data.decode("utf-8"), patch_rows).encode("utf-8")
                zout.writestr(item, data)
    return worksheet_name


def main() -> None:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Patch MOF SDI review values into an existing xlsx safely.")
    parser.add_argument("source", type=Path)
    parser.add_argument("patch_json", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--assignee", default=None, help="Require every patched row to match this 担当 value.")
    args = parser.parse_args()

    try:
        patch_spec = json.loads(args.patch_json.read_text(encoding="utf-8"))
        worksheet_name = patch_xlsx(args.source, args.output, patch_spec, args.assignee)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
    print(json.dumps({"output": str(args.output), "worksheet": worksheet_name}, ensure_ascii=True))


if __name__ == "__main__":
    main()
