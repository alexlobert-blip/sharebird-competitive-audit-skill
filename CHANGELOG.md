# Changelog

All notable changes to this plugin will be documented here.

## [0.1.0] - 2026-05-26

### Added
- Initial release.
- `sharebird-competitive-audit` skill — six-step linear flow (hypothesis intake → refinement → competitor seed + expansion → acquisition → per-report extraction with visual flags → synthesis).
- Three-filter rubric (credibility / commercial interest / fresh take) for hypothesis pressure-testing.
- Auto-fill of 9 of 13 audit columns from extracted PDF text; visual-flag (orange fill) on the 3 human-judged columns (design density / quote treatment / chart types).
- Pre-read pack per report — structured 1-page checklist of what to look for during the slow read.
- Bundled XLSX template (`competitive-audit-blank.xlsx`) with three tabs (Read me / Worked example / Blank template) and cell-comment prompts on the keystone columns.
- `scripts/fill_competitive_audit.py` — openpyxl writer that converts a JSON payload into a populated XLSX, applying the orange flag fill to any cell containing `[Read & confirm]`.
- Vendored extractors from `sharebird-launch-brief` (extract_artifact_text, fetch_google_doc, fetch_google_sheet) and `ingest_inputs.py` from `sharebird-unicorn-canvas` so the working-folder auto-detection pattern carries over.
- MIT license, plugin manifest at `.claude-plugin/plugin.json`, marketplace manifest for single-plugin install.

### Known limitations
- PDF extraction is macOS-only (uses `textutil` via the vendored `extract_artifact_text.py`). Linux/Windows users hitting a PDF should convert to `.docx` first or paste excerpts.
- Gated reports (analyst paywalls, registration-required) require the user to register + upload manually.
- No live Google Sheets output — XLSX-only in v1.
- Three visual-judgment columns are deliberately NOT auto-filled. Visual flag only — no hard read-gate.

### Companion to
- The Jeremy Hemsworth Sharebird playbook on building State-of-Product-style reports.
- The `Jeremy-Hemsworth-Competitive-Audit.xlsx` template (bundled as `competitive-audit-blank.xlsx`).
- The `sharebird-unicorn-canvas` plugin (sibling skill, separate repo for now).
