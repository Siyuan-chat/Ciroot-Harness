"""Find completed CA judgments matching target rows by application, publication, or title."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
OD_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def qname(ns: str, tag: str) -> str:
    return f"{{{ns}}}{tag}"


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass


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


def cell_value(cell: ET.Element, shared: list[str]) -> str:
    kind = cell.get("t")
    if kind == "s":
        node = cell.find(qname(MAIN_NS, "v"))
        if node is None or node.text is None:
            return ""
        index = int(node.text)
        return shared[index] if index < len(shared) else ""
    if kind == "inlineStr":
        return "".join(t.text or "" for t in cell.iter(qname(MAIN_NS, "t")))
    node = cell.find(qname(MAIN_NS, "v"))
    return "" if node is None or node.text is None else node.text


def workbook_sheet_paths(zf: zipfile.ZipFile) -> list[tuple[str, str]]:
    workbook = ET.fromstring(zf.read("xl/workbook.xml"))
    rel_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    rels = {r.get("Id"): r.get("Target") for r in rel_root.findall(qname(REL_NS, "Relationship")) if r.get("Target")}
    rid_key = qname(OD_REL_NS, "id")
    paths = []
    for sheet in workbook.findall(f".//{qname(MAIN_NS, 'sheet')}"):
        target = rels.get(sheet.get(rid_key))
        if not target:
            continue
        if target.startswith("/"):
            resolved = target.lstrip("/")
        elif target.startswith("xl/"):
            resolved = target
        else:
            resolved = f"xl/{target}"
        paths.append((sheet.get("name") or "", resolved.replace("\\", "/")))
    return paths


def read_rows(zf: zipfile.ZipFile, sheet_path: str) -> dict[int, dict[str, str]]:
    shared = load_shared_strings(zf)
    root = ET.fromstring(zf.read(sheet_path))
    result: dict[int, dict[str, str]] = {}
    data = root.find(qname(MAIN_NS, "sheetData"))
    if data is None:
        return result
    for row in data.findall(qname(MAIN_NS, "row")):
        row_no = int(row.get("r") or 0)
        values = {}
        for cell in row.findall(qname(MAIN_NS, "c")):
            ref = cell.get("r")
            if ref:
                values[col_from_ref(ref)] = cell_value(cell, shared)
        result[row_no] = values
    return result


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", str(value or ""))
    return re.sub(r"[\s\-－_/\\:：・.,，。()（）\[\]【】]", "", value).lower()


def publication_tokens(value: str) -> set[str]:
    normalized = unicodedata.normalize("NFKC", str(value or ""))
    patterns = [
        r"(?:特開|特表|特許)\s*\d{4,10}(?:-\d{1,6})?",
        r"WO\s*\d{2,4}(?:[-/]?\d{3,8})",
        r"JP\s*\d{4,12}[A-Z]?",
    ]
    tokens = set()
    for pattern in patterns:
        tokens.update(normalize(m.group(0)) for m in re.finditer(pattern, normalized, flags=re.IGNORECASE))
    if not tokens and normalize(value):
        tokens.add(normalize(value))
    return tokens


def find_col(header: dict[str, str], *prefixes: str) -> str | None:
    for prefix in prefixes:
        for col, value in header.items():
            if str(value or "").strip() == prefix:
                return col
    for col, value in header.items():
        compact = str(value or "").strip()
        for prefix in prefixes:
            if compact.startswith(prefix):
                return col
    return None


def select_main_sheet(workbook: Path) -> tuple[str, dict[int, dict[str, str]], dict[str, str]]:
    with zipfile.ZipFile(workbook, "r") as zf:
        for sheet_name, sheet_path in workbook_sheet_paths(zf):
            rows = read_rows(zf, sheet_path)
            header = rows.get(1, {})
            if find_col(header, "No.") and find_col(header, "出願番号") and find_col(header, "公報番号"):
                return sheet_name, rows, header
    raise ValueError(f"No CA worksheet found in {workbook}")


def extract_records(workbook: Path, require_judgment: bool) -> tuple[str, list[dict]]:
    sheet_name, rows, header = select_main_sheet(workbook)
    columns = {
        "no": find_col(header, "No."),
        "application": find_col(header, "出願番号"),
        "title": find_col(header, "発明の名称"),
        "publication": find_col(header, "公報番号"),
        "assignee": find_col(header, "担当"),
        "review_date": find_col(header, "判定日"),
        "judgment": find_col(header, "判定ハンテイ", "判定"),
        "important": find_col(header, "重要特許ジュウヨウトッキョ", "重要特許"),
        "reason": find_col(header, "重要特許とした理由"),
        "patent_type": find_col(header, "特許種別"),
        "use": find_col(header, "用途"),
        "use_note": find_col(header, "備考（用途）"),
        "hkust": find_col(header, "HKUST-1"),
        "mof303": find_col(header, "MOF-303"),
        "mof274": find_col(header, "MOF-274"),
        "uio66": find_col(header, "UiO-66"),
        "mof74": find_col(header, "MOF-74"),
        "zif8": find_col(header, "ZIF-8"),
        "mil100": find_col(header, "MIL-100Fe"),
        "unrestricted": find_col(header, "限定なし"),
        "formula": find_col(header, "組成式"),
        "other_mof": find_col(header, "MOF（その他）"),
        "note": find_col(header, "備考ビコウ", "備考"),
    }
    output = []
    for row_no, values in sorted(rows.items()):
        if row_no == 1:
            continue
        get = lambda key: values.get(columns[key], "") if columns.get(key) else ""
        if not str(get("no")).strip():
            continue
        if require_judgment and not str(get("judgment")).strip():
            continue
        output.append({"excel_row": row_no, **{key: get(key) for key in columns}})
    return sheet_name, output


def match_priority(target: dict, history: dict) -> tuple[int, list[str]]:
    reasons = []
    if normalize(target["application"]) and normalize(target["application"]) == normalize(history["application"]):
        reasons.append("exact_application")
    if publication_tokens(target["publication"]) & publication_tokens(history["publication"]):
        reasons.append("exact_publication")
    if normalize(target["title"]) and normalize(target["title"]) == normalize(history["title"]):
        reasons.append("exact_title")
    score = 100 if "exact_application" in reasons else 90 if "exact_publication" in reasons else 50 if "exact_title" in reasons else 0
    return score, reasons


def main() -> None:
    configure_stdio()
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path)
    parser.add_argument("history_root", type=Path)
    parser.add_argument("--assignee", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    target_path = args.target.resolve()
    target_sheet, target_rows = extract_records(target_path, require_judgment=False)
    targets = [r for r in target_rows if str(r["assignee"]).strip() == args.assignee]

    history_files = [p for p in args.history_root.rglob("*.xlsx") if p.resolve() != target_path and not p.name.startswith("~$")]
    histories = []
    errors = []
    for workbook in history_files:
        try:
            sheet_name, records = extract_records(workbook, require_judgment=True)
            for record in records:
                record["workbook"] = str(workbook)
                record["sheet"] = sheet_name
                histories.append(record)
        except Exception as exc:
            errors.append({"workbook": str(workbook), "error": str(exc)})

    items = []
    for target in targets:
        matches = []
        for historical in histories:
            score, reasons = match_priority(target, historical)
            if score:
                matches.append({"score": score, "reasons": reasons, **historical})
        matches.sort(key=lambda m: (-m["score"], m["workbook"], m["excel_row"]))
        items.append({"target": target, "matches": matches})

    result = {
        "target_workbook": str(target_path),
        "target_sheet": target_sheet,
        "assignee": args.assignee,
        "target_rows": len(targets),
        "history_workbooks_scanned": len(history_files),
        "completed_history_rows": len(histories),
        "matched_target_rows": sum(bool(item["matches"]) for item in items),
        "items": items,
        "errors": errors,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("target_rows", "history_workbooks_scanned", "completed_history_rows", "matched_target_rows")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
