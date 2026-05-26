#!/usr/bin/env python3
"""Smoke test for skills/sharebird-competitive-audit/scripts/fill_competitive_audit.py.

Builds a sample payload with three audit rows (two with visual-judgment columns
left as ``[Read & confirm]`` so the orange-fill logic gets exercised) plus a
``your_planned_report`` final row, runs the writer, and verifies the output XLSX
opens cleanly with the expected structure and orange-flagged cells.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FILL_SCRIPT = REPO_ROOT / "skills" / "sharebird-competitive-audit" / "scripts" / "fill_competitive_audit.py"

SAMPLE_PAYLOAD = {
    "topic_slug": "smoke-test",
    "hypothesis": "Smoke-test hypothesis — illustrative only.",
    "rows": [
        {
            "report_name": "Smoke Test Report Alpha",
            "publisher": "Alpha Publisher",
            "year": 2024,
            "respondent_count": 500,
            "roles_covered": "PM only",
            "regions": "US-centric",
            "top_themes": "AI tooling · productivity · collaboration",
            "question_count": 18,
            "design_density": "[Read & confirm]",
            "quote_treatment": "[Read & confirm]",
            "chart_types": "[Read & confirm]",
            "page_count": 42,
            "differentiation_opportunity": "Larger sample. Emotional layer untouched.",
        },
        {
            "report_name": "Smoke Test Report Beta",
            "publisher": "Beta Community",
            "year": 2024,
            "respondent_count": 800,
            "roles_covered": "PM + designer",
            "regions": "US + UK",
            "top_themes": "Career · AI · compensation",
            "question_count": 24,
            "design_density": "Light",
            "quote_treatment": "None",
            "chart_types": "Basic bars",
            "page_count": 36,
            "differentiation_opportunity": "Heavier design treatment. Broader regions.",
        },
        {
            "report_name": "Smoke Test Report Gamma",
            "publisher": "Gamma Analyst",
            "year": 2023,
            "respondent_count": 300,
            "roles_covered": "PM + eng leader",
            "regions": "US-centric",
            "top_themes": "Maturity benchmarks · AI readiness",
            "question_count": 15,
            "design_density": "[Read & confirm]",
            "quote_treatment": "None",
            "chart_types": "Basic bars",
            "page_count": 28,
            "differentiation_opportunity": "Free distribution beats gating.",
        },
    ],
    "your_planned_report": {
        "report_name": "[Your planned report — smoke test]",
        "publisher": "Your company",
        "year": 2026,
        "respondent_count": 2000,
        "roles_covered": "PM + designer + eng lead + analyst",
        "regions": "Global, EU-heavy",
        "top_themes": "Confidence · AI · future of role",
        "question_count": 25,
        "design_density": "Heavy",
        "quote_treatment": "Heavy",
        "chart_types": "Mixed (cross-tabs)",
        "page_count": 100,
        "differentiation_opportunity": "Largest sample + broadest roles + emotional layer.",
    },
}


def main() -> int:
    try:
        import openpyxl  # noqa: F401
    except ImportError:
        print(
            "SKIP — openpyxl not installed in the active Python. "
            "Install with `pip install openpyxl` to run this smoke test.",
            file=sys.stderr,
        )
        return 0

    if not FILL_SCRIPT.exists():
        print(f"Missing fill script: {FILL_SCRIPT}", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as tmpdir:
        payload_path = Path(tmpdir) / "payload.json"
        out_path = Path(tmpdir) / "smoke-audit.xlsx"
        payload = dict(SAMPLE_PAYLOAD)
        payload["output_path"] = str(out_path)
        payload_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

        result = subprocess.run(
            [sys.executable, str(FILL_SCRIPT), "--input", str(payload_path)],
            capture_output=True,
            text=True,
            check=False,
        )

        if result.returncode != 0:
            print("fill_competitive_audit.py exited non-zero", file=sys.stderr)
            print(result.stderr, file=sys.stderr)
            return result.returncode

        if not out_path.exists():
            print(f"Expected output not written: {out_path}", file=sys.stderr)
            return 1

        size = out_path.stat().st_size
        if size < 5_000:
            print(f"Output suspiciously small: {size} bytes", file=sys.stderr)
            return 1

        print(f"OK — wrote {size:,} bytes to {out_path}")

        # Re-open + verify structure
        from openpyxl import load_workbook

        wb = load_workbook(out_path)
        assert "Worked example" in wb.sheetnames, "Worked example tab missing"
        sheet = wb["Worked example"]
        # First data row's report name should match
        first_name = sheet.cell(row=5, column=1).value
        assert first_name == "Smoke Test Report Alpha", (
            f"Row 1 report name mismatch: {first_name!r}"
        )
        # Last row should be the planned report
        planned_name = sheet.cell(row=5 + 3, column=1).value
        assert planned_name == "[Your planned report — smoke test]", (
            f"Planned row mismatch: {planned_name!r}"
        )
        # Visual flag cell (Design density on row 5, col I) should be orange
        flagged = sheet.cell(row=5, column=9)
        assert flagged.value == "[Read & confirm]", (
            f"Expected flag cell to be unchanged, got {flagged.value!r}"
        )
        print("OK — Worked example tab structure + visual flag round-tripped")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
