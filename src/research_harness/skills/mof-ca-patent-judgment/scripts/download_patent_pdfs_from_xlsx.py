"""
Extract patent PDF hyperlinks from an SDI workbook and download them.

Default behavior is safe:
- Use --dry-run to only produce a manifest without network access.
- Auto-detect the main worksheet by required SDI headers.
- Prefer worksheet hyperlinks whose URL contains type=pdf.
- Filter by 担当/assignee when requested.
- Save downloaded PDFs into the requested folder and skip existing files.
- Reject non-PDF/login/error pages instead of saving them with a .pdf suffix.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
OD_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REQUIRED_HEADERS = {"No.", "出願番号", "公報番号", "担当タントウ"}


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


def normalize_text(value: str) -> str:
    return str(value or "").strip()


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
        if REQUIRED_HEADERS.issubset(set(rows.get(1, {}).values())):
            return path
    raise ValueError("Could not auto-detect main worksheet by required headers")


def read_hyperlinks(zf: zipfile.ZipFile, sheet_xml: str) -> dict[str, str]:
    root = ET.fromstring(zf.read(sheet_xml))
    rels_path = str(Path(sheet_xml).parent / "_rels" / (Path(sheet_xml).name + ".rels")).replace("\\", "/")
    try:
        rel_root = ET.fromstring(zf.read(rels_path))
    except KeyError:
        return {}
    rels = {
        rel.get("Id"): rel.get("Target")
        for rel in rel_root.findall(qname(REL_NS, "Relationship"))
        if rel.get("Type", "").endswith("/hyperlink")
    }
    result: dict[str, str] = {}
    hyperlinks = root.find(qname(MAIN_NS, "hyperlinks"))
    if hyperlinks is None:
        return result
    rid_key = qname(OD_REL_NS, "id")
    for link in hyperlinks.findall(qname(MAIN_NS, "hyperlink")):
        ref = link.get("ref")
        rid = link.get(rid_key)
        if ref and rid in rels:
            result[ref] = rels[rid]
    return result


def filename_from_publication(publication: str) -> str:
    raw = normalize_text(publication).replace("\r", "\n")
    first_line = next((line.strip() for line in raw.split("\n") if line.strip()), raw)
    normalized = first_line.translate(str.maketrans("０１２３４５６７８９－", "0123456789-"))
    m = re.search(r"(?:特開|特表)\s*(\d{4})-(\d{1,6})", normalized)
    if m:
        return f"JPA-{m.group(1)}{int(m.group(2)):06d}.pdf"
    m = re.search(r"特許\s*(\d{4,10})", normalized)
    if m:
        return f"JPB-{int(m.group(1)):010d}.pdf"
    m = re.search(r"WO\s*(\d{2,4})-(\d{1,6})", normalized, flags=re.IGNORECASE)
    if m:
        return f"WO-{m.group(1)}{int(m.group(2)):06d}.pdf"
    compact = re.sub(r"[^A-Za-z0-9]+", "_", normalized).strip("_")
    return f"{compact or 'patent'}.pdf"


def build_manifest(workbook: Path, sheet_request: str, output_dir: Path, assignee: str | None) -> tuple[str, list[dict]]:
    with zipfile.ZipFile(workbook, "r") as zf:
        sheet_xml = resolve_sheet_xml(zf, sheet_request)
        rows = read_sheet_rows(zf, sheet_xml)
        hyperlinks = read_hyperlinks(zf, sheet_xml)

    header = rows.get(1, {})
    header_to_col = {value: col for col, value in header.items()}
    no_col = header_to_col.get("No.", "A")
    app_col = header_to_col.get("出願番号", "B")
    pub_col = header_to_col.get("公報番号", "D")
    assignee_col = header_to_col.get("担当タントウ", "N")

    records = []
    for row_no, row in sorted(rows.items()):
        if row_no == 1:
            continue
        if assignee and row.get(assignee_col) != assignee:
            continue
        no_value = row.get(no_col, "")
        if not no_value:
            continue
        row_links = {ref: url for ref, url in hyperlinks.items() if row_from_ref(ref) == row_no}
        pdf_candidates = [
            (ref, url)
            for ref, url in row_links.items()
            if "type=pdf" in urllib.parse.unquote(url).lower()
        ]
        preferred = [item for item in pdf_candidates if col_from_ref(item[0]) == pub_col]
        chosen = (preferred or pdf_candidates or [(None, None)])[0]
        filename = filename_from_publication(row.get(pub_col, ""))
        records.append(
            {
                "excel_row": row_no,
                "no": no_value,
                "assignee": row.get(assignee_col, ""),
                "application_number": row.get(app_col, ""),
                "publication_number": row.get(pub_col, ""),
                "pdf_url_cell": chosen[0],
                "pdf_url": chosen[1],
                "filename": filename,
                "output_path": str(output_dir / filename),
                "all_row_links": row_links,
            }
        )
    return sheet_xml, records


def looks_like_pdf(data: bytes) -> bool:
    return b"%PDF" in data[:1024]


def download_pdf(url: str, output_path: Path, timeout: int, overwrite: bool) -> dict:
    if output_path.exists() and not overwrite:
        return {"status": "skipped_existing", "bytes": output_path.stat().st_size}
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CodexPatentDownloader/1.0",
            "Accept": "application/pdf,*/*",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = response.read()
        content_type = response.headers.get("content-type", "")
        final_url = response.geturl()
    if not looks_like_pdf(data):
        preview = data[:200].decode("utf-8", errors="replace")
        return {"status": "not_pdf", "content_type": content_type, "final_url": final_url, "preview": preview}
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(data)
    return {"status": "downloaded", "bytes": len(data), "content_type": content_type, "final_url": final_url}


def main() -> None:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Extract and download patent PDFs from Excel hyperlinks.")
    parser.add_argument("workbook", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--sheet", default="auto", help="Worksheet XML path, sheet name, or auto.")
    parser.add_argument("--assignee", default=None)
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--sleep", type=float, default=0.5)
    args = parser.parse_args()

    try:
        sheet_xml, manifest = build_manifest(args.workbook, args.sheet, args.output_dir, args.assignee)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
    for record in manifest:
        if not record["pdf_url"]:
            record["download"] = {"status": "no_pdf_link"}
            continue
        if args.dry_run:
            record["download"] = {"status": "dry_run"}
            continue
        try:
            record["download"] = download_pdf(record["pdf_url"], Path(record["output_path"]), args.timeout, args.overwrite)
        except Exception as exc:
            record["download"] = {"status": "error", "error": str(exc)}
        time.sleep(args.sleep)

    summary = {
        "workbook": str(args.workbook),
        "worksheet": sheet_xml,
        "output_dir": str(args.output_dir),
        "assignee": args.assignee,
        "dry_run": args.dry_run,
        "records": len(manifest),
        "status_counts": {},
        "items": manifest,
    }
    for record in manifest:
        status = record.get("download", {}).get("status", "unknown")
        summary["status_counts"][status] = summary["status_counts"].get(status, 0) + 1

    manifest_path = args.manifest or (args.output_dir / "download_manifest.json")
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {k: summary[k] for k in ["worksheet", "records", "status_counts"]} | {"manifest": str(manifest_path)},
            ensure_ascii=True,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
