#!/usr/bin/env python3
"""Fill a copy of the bundled competitive-audit XLSX with the user's findings.

Reads a JSON payload (stdin or --input <file>), writes the rows into a fresh
copy of ``templates/competitive-audit-blank.xlsx``, applies an orange fill to
any cell whose value is ``[Read & confirm]`` (the visual flag for the three
human-judged columns), and saves the result to ``output_path``.

Payload shape::

    {
      "topic_slug": "state-of-product-2026",
      "hypothesis": "Your locked one-line hypothesis (optional, written into Read me)",
      "rows": [
        {
          "report_name": "...",
          "publisher": "...",
          "year": 2024,
          "respondent_count": 500,
          "roles_covered": "PM only",
          "regions": "US-centric",
          "top_themes": "AI tooling · productivity · job satisfaction",
          "question_count": 18,
          "design_density": "[Read & confirm]",
          "quote_treatment": "[Read & confirm]",
          "chart_types": "[Read & confirm]",
          "page_count": 42,
          "differentiation_opportunity": "Larger sample. Emotional layer untouched."
        }
      ],
      "your_planned_report": { ... same shape ... },
      "output_path": "~/Downloads/competitive-audit-{slug}.xlsx"
    }
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from openpyxl import load_workbook
    from openpyxl.styles import PatternFill
except ImportError as exc:
    sys.stderr.write(
        "openpyxl is required. Install with `pip install openpyxl`.\n"
    )
    raise SystemExit(1) from exc


SCRIPT_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = SCRIPT_DIR.parent / "templates" / "competitive-audit-blank.xlsx"
WORKED_TAB = "Worked example"

HEADER_ROW = 4
DATA_START_ROW = 5

# Column letters in order (matches the bundled template's column layout)
COLUMNS = [
    "report_name",            # A
    "publisher",              # B
    "year",                   # C
    "respondent_count",       # D
    "roles_covered",          # E
    "regions",                # F
    "top_themes",             # G
    "question_count",         # H
    "design_density",         # I  (human-judged)
    "quote_treatment",        # J  (human-judged)
    "chart_types",            # K  (human-judged)
    "page_count",             # L
    "differentiation_opportunity",  # M
]

# Cells with this value get an orange fill applied
FLAG_VALUE = "[Read & confirm]"
ORANGE_FILL = PatternFill("solid", fgColor="FEF2DD")


def _load_payload(path: str | None) -> dict[str, Any]:
    if path:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return json.load(sys.stdin)


def _resolve_output(path_str: str | None, slug: str | None) -> Path:
    if path_str:
        return Path(path_str).expanduser()
    default_name = f"competitive-audit-{slug or 'unnamed'}.xlsx"
    return Path.home() / "Downloads" / default_name


def _write_row(sheet, row_index: int, row: dict[str, Any]) -> None:
    """Write one audit row into the sheet at ``row_index``. Applies the orange
    flag fill to any cell whose value is ``[Read & confirm]``.
    """
    for col_offset, key in enumerate(COLUMNS, start=1):
        value = row.get(key, "")
        cell = sheet.cell(row=row_index, column=col_offset, value=value)
        if isinstance(value, str) and value.strip() == FLAG_VALUE:
            cell.fill = ORANGE_FILL


def fill_audit(payload: dict[str, Any], output_path: Path) -> Path:
    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(
            f"Template missing: {TEMPLATE_PATH}. Re-install the plugin or rebuild."
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(TEMPLATE_PATH, output_path)

    wb = load_workbook(output_path)
    if WORKED_TAB not in wb.sheetnames:
        raise ValueError(f"Expected tab '{WORKED_TAB}' missing in {output_path}")
    sheet = wb[WORKED_TAB]

    rows = payload.get("rows") or []
    for offset, row in enumerate(rows):
        if not isinstance(row, dict):
            continue
        _write_row(sheet, DATA_START_ROW + offset, row)

    # Final row reserved for the user's planned report
    planned = payload.get("your_planned_report")
    if isinstance(planned, dict):
        _write_row(sheet, DATA_START_ROW + len(rows), planned)

    wb.save(output_path)
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", help="Path to a JSON payload file. Reads stdin if omitted."
    )
    parser.add_argument(
        "--output", help="Override the output path."
    )
    args = parser.parse_args()

    try:
        payload = _load_payload(args.input)
    except json.JSONDecodeError as exc:
        sys.stderr.write(f"Invalid JSON: {exc}\n")
        return 2

    output_path = _resolve_output(
        args.output or payload.get("output_path"),
        payload.get("topic_slug"),
    )

    try:
        written = fill_audit(payload, output_path)
    except (FileNotFoundError, ValueError) as exc:
        sys.stderr.write(f"{exc}\n")
        return 1

    print(str(written))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
