"""
Validate structural and workflow-critical parts of a patched MOF/PCP SDI xlsx.

Checks:
- package is readable as .xlsx/.zip;
- main worksheet XML parses;
- namespace prefixes listed in mc:Ignorable are declared;
- dataValidations exist and P/S/T dropdown lists are present;
- with --source and --assignee, only target rows O:AF may differ;
- target rows have valid judgment/dropdown values;
- R is filled only when Q=○;
- Q and MOF marker columns use only blank or ○.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
OD_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REQUIRED_HEADERS = {"No.", "出願番号", "公報番号", "担当タントウ"}
PROTECTED_COMPARE_COLUMNS = []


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


def columns_between(start: str, end: str) -> list[str]:
    return [index_to_col(i) for i in range(col_to_index(start), col_to_index(end) + 1)]


REVIEW_COLUMNS = set(columns_between("O", "AF"))
COMPARE_COLUMNS = columns_between("A", "AG")
MARKER_COLUMNS = columns_between("V", "AC") + ["AE"]
NOISE_JUDGMENTS = {"×ノイズ", "'-自社特許"}


class ErrorCollector:
    def __init__(self, limit: int = 80) -> None:
        self.limit = limit
        self.errors: list[str] = []
        self.truncated = False

    def add(self, message: str) -> None:
        if len(self.errors) < self.limit:
            self.errors.append(message)
        else:
            self.truncated = True

    def extend(self, messages: list[str]) -> None:
        for message in messages:
            self.add(message)

    def result(self) -> list[str]:
        if self.truncated:
            return self.errors + ["Additional errors omitted after limit"]
        return self.errors


def col_from_ref(ref: str) -> str:
    match = re.match(r"[A-Z]+", ref or "")
    if not match:
        raise ValueError(f"Invalid cell reference: {ref}")
    return match.group(0)


def load_shared_strings(zf: zipfile.ZipFile) -> list[str]:
    try:
        root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    except KeyError:
        return []
    return ["".join(t.text or "" for t in si.iter(qname(MAIN_NS, "t"))) for si in root.findall(qname(MAIN_NS, "si"))]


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
        if REQUIRED_HEADERS.issubset(set(rows.get(1, {}).values())):
            return path
    raise ValueError("Could not auto-detect main worksheet by required headers")


def parse_list_formula(text: str | None) -> list[str]:
    value = (text or "").strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        value = value[1:-1]
    return value.split(",") if value else []


def ref_range_columns(ref_range: str) -> list[str]:
    start_ref, _, end_ref = ref_range.partition(":")
    start_col = col_from_ref(start_ref)
    end_col = col_from_ref(end_ref or start_ref)
    return columns_between(start_col, end_col)


def dropdowns_by_column(xml: str) -> dict[str, list[str]]:
    root = ET.fromstring(xml)
    result: dict[str, list[str]] = {}
    data_validations = root.find(qname(MAIN_NS, "dataValidations"))
    if data_validations is None:
        return result
    for validation in data_validations.findall(qname(MAIN_NS, "dataValidation")):
        if validation.get("type") != "list":
            continue
        formula = validation.find(qname(MAIN_NS, "formula1"))
        values = parse_list_formula(formula.text if formula is not None else "")
        for segment in (validation.get("sqref") or "").split():
            for col in ref_range_columns(segment):
                result[col] = values
    return result


def structural_validate(zf: zipfile.ZipFile, worksheet_name: str) -> tuple[str, list[str]]:
    errors: list[str] = []
    if worksheet_name not in zf.namelist():
        return "", [f"Missing {worksheet_name}"]
    xml = zf.read(worksheet_name).decode("utf-8")

    try:
        ET.fromstring(xml)
    except Exception as exc:
        errors.append(f"Worksheet XML parse failed: {exc}")

    start_tag = xml.split(">", 1)[0]
    ignorable_match = re.search(r'mc:Ignorable="([^"]+)"', start_tag)
    if ignorable_match:
        for prefix in ignorable_match.group(1).split():
            if f"xmlns:{prefix}=" not in start_tag:
                errors.append(f"Missing namespace declaration for ignorable prefix: {prefix}")

    if "<dataValidations" not in xml:
        errors.append("Missing dataValidations in worksheet")

    dropdowns = dropdowns_by_column(xml) if not errors or "<dataValidations" in xml else {}
    for col in ("P", "S", "T"):
        if col not in dropdowns:
            errors.append(f"Missing list data validation for column {col}")

    return xml, errors


def header_column(rows: dict[int, dict[str, str]], header_name: str, default: str) -> str:
    header_to_col = {value: col for col, value in rows.get(1, {}).items()}
    return header_to_col.get(header_name, default)


def target_row_numbers(rows: dict[int, dict[str, str]], assignee: str | None) -> set[int]:
    if assignee is None:
        no_col = header_column(rows, "No.", "A")
        return {row_no for row_no, values in rows.items() if row_no != 1 and values.get(no_col)}
    assignee_col = header_column(rows, "担当タントウ", "N")
    return {row_no for row_no, values in rows.items() if row_no != 1 and values.get(assignee_col, "") == assignee}


def compare_to_source(
    source_rows: dict[int, dict[str, str]],
    output_rows: dict[int, dict[str, str]],
    assignee: str | None,
    errors: ErrorCollector,
) -> set[int]:
    target_rows = target_row_numbers(source_rows, assignee)
    if assignee is not None and not target_rows:
        errors.add(f"No rows found for assignee {assignee!r} in source workbook")

    max_row = max(set(source_rows) | set(output_rows))
    for row_no in range(2, max_row + 1):
        is_target = row_no in target_rows
        for col in COMPARE_COLUMNS:
            before = source_rows.get(row_no, {}).get(col, "")
            after = output_rows.get(row_no, {}).get(col, "")
            if before == after:
                continue
            if not is_target:
                errors.add(f"Non-target row {row_no} column {col} changed")
            elif col not in REVIEW_COLUMNS:
                errors.add(f"Target row {row_no} protected column {col} changed")
    return target_rows


def validate_target_values(
    rows: dict[int, dict[str, str]],
    target_rows: set[int],
    dropdowns: dict[str, list[str]],
    errors: ErrorCollector,
) -> None:
    p_allowed = set(dropdowns.get("P", []))
    s_allowed = set(dropdowns.get("S", []))
    t_allowed = set(dropdowns.get("T", []))

    for row_no in sorted(target_rows):
        row = rows.get(row_no, {})
        p_val = row.get("P", "")
        q_val = row.get("Q", "")
        r_val = row.get("R", "").strip()
        s_val = row.get("S", "")
        t_val = row.get("T", "")

        if not row.get("O", ""):
            errors.add(f"Target row {row_no} has blank O 判定日")
        if not p_val:
            errors.add(f"Target row {row_no} has blank P 判定")
        elif p_allowed and p_val not in p_allowed:
            errors.add(f"Target row {row_no} P value is not in dropdown list: {p_val!r}")

        if s_val and s_allowed and s_val not in s_allowed:
            errors.add(f"Target row {row_no} S value is not in dropdown list: {s_val!r}")
        if t_val and t_allowed and t_val not in t_allowed:
            errors.add(f"Target row {row_no} T value is not in dropdown list: {t_val!r}")

        if p_val and p_val not in NOISE_JUDGMENTS:
            if not s_val:
                errors.add(f"Target row {row_no} is non-noise but has blank S 特許種別")
            if not t_val:
                errors.add(f"Target row {row_no} is non-noise but has blank T 用途")

        if q_val not in ("", "○"):
            errors.add(f"Target row {row_no} Q 重要特許 must be blank or ○, got {q_val!r}")
        if q_val == "○" and not r_val:
            errors.add(f"Target row {row_no} has Q=○ but blank R reason")
        if q_val != "○" and r_val:
            errors.add(f"Target row {row_no} has R reason but Q is not ○")

        for col in MARKER_COLUMNS:
            value = row.get(col, "")
            if value not in ("", "○"):
                errors.add(f"Target row {row_no} {col} marker must be blank or ○, got {value!r}")
        if row.get("AD", "") == "○":
            errors.add(f"Target row {row_no} AD 組成式 contains marker ○; AD must be formula text or blank")


def validate(workbook: Path, worksheet_request: str = "auto", source: Path | None = None, assignee: str | None = None) -> list[str]:
    errors = ErrorCollector()
    try:
        with zipfile.ZipFile(workbook, "r") as zf:
            worksheet_name = resolve_sheet_xml(zf, worksheet_request)
            xml, structural_errors = structural_validate(zf, worksheet_name)
            errors.extend(structural_errors)
            output_rows = read_sheet_rows(zf, worksheet_name)
            dropdowns = dropdowns_by_column(xml) if xml else {}
    except Exception as exc:
        return [f"Package/read validation failed: {exc}"]

    target_rows = target_row_numbers(output_rows, assignee)
    if source is not None:
        try:
            with zipfile.ZipFile(source, "r") as source_zf:
                source_sheet = resolve_sheet_xml(source_zf, worksheet_request)
                source_rows = read_sheet_rows(source_zf, source_sheet)
        except Exception as exc:
            errors.add(f"Source workbook read failed: {exc}")
            source_rows = {}
        if source_rows:
            target_rows = compare_to_source(source_rows, output_rows, assignee, errors)

    validate_target_values(output_rows, target_rows, dropdowns, errors)
    return errors.result()


def main() -> None:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Validate a patched MOF SDI xlsx.")
    parser.add_argument("workbook", type=Path)
    parser.add_argument("worksheet", nargs="?", default="auto", help="Worksheet XML path, sheet name, or auto.")
    parser.add_argument("--sheet", dest="sheet", default=None, help="Worksheet XML path, sheet name, or auto.")
    parser.add_argument("--source", type=Path, default=None, help="Original workbook used for preservation checks.")
    parser.add_argument("--assignee", default=None, help="Target 担当 value for semantic checks.")
    args = parser.parse_args()

    worksheet = args.sheet or args.worksheet
    errors = validate(args.workbook, worksheet, args.source, args.assignee)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)
    print("OK")


if __name__ == "__main__":
    main()
