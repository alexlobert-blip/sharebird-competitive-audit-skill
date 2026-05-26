# sharebird-competitive-audit

A Claude Code plugin that walks a PMM through Step 1 of the Jeremy Hemsworth playbook — the competitive audit you should run BEFORE you fund a state-of-X research report.

The audit is the highest-leverage step in the playbook and the one most PMMs skip because it's slow. This skill makes the slow read tractable without replacing it.

## What you get

The skill runs a six-step flow:

1. **Hypothesis intake** — what report you're building, who it's for, your hunch about differentiation.
2. **Hypothesis refinement** — pressure-tests your hunch against three filters (credibility / commercial interest / fresh take).
3. **Competitor seed + expansion** — you seed the list with what you know; the skill expands via WebSearch, surfacing category-adjacent reports you might have missed (community pubs, analyst gated reports, alliance reports).
4. **Acquisition** — auto-fetches accessible reports; prompts you to register + upload the gated ones.
5. **Per-report extraction with visual flags** — auto-fills 9 of 13 columns the LLM can read confidently from PDF text; deliberately leaves three columns (Design density / Quote treatment / Chart types) as `[Read & confirm]` orange-flagged cells because they require visual judgment.
6. **Synthesis** — populates the bundled audit XLSX at `~/Downloads/competitive-audit-{slug}.xlsx` plus a Markdown briefing in chat surfacing white-space cells and differentiation candidates.

The key design move: a **pre-read pack per report** — a structured 1-page Markdown checklist of what to extract while reading each PDF, with page numbers and section names. Makes the slow read more valuable; doesn't replace it.

## Install

### Option A — download the latest release zip

```bash
curl -L -o sharebird-competitive-audit.zip \
  https://github.com/alexlobert-blip/sharebird-competitive-audit-skill/releases/latest/download/sharebird-competitive-audit-v0.1.0.zip
unzip sharebird-competitive-audit.zip -d ~/sharebird-competitive-audit
```

Then add the skill through your Claude client — Claude.app: Customize → Skills → `+` → point at the unzipped `skills/sharebird-competitive-audit/` directory.

(For future versions, browse https://github.com/alexlobert-blip/sharebird-competitive-audit-skill/releases and grab the latest `.zip`.)

### Option B — clone the repo and symlink

```bash
git clone https://github.com/alexlobert-blip/sharebird-competitive-audit-skill.git
cd sharebird-competitive-audit-skill

# Symlink into the Claude Code CLI skills directory:
make install

# Or build your own .zip for distribution:
make plugin
```

## Use

Once installed, start a Claude Code conversation and say one of:

- *"I want to audit the competitive landscape before we fund a state-of-product report"*
- *"What state-of reports already exist on [topic]?"*
- *"Help me research the landscape before scoping our research budget"*
- *"Should we do a state-of report? Audit what's out there first"*

The skill will walk Steps 1–6, prompt you for uploads when reports are gated, and emit a populated XLSX + Markdown briefing.

## What's inside

```
sharebird-competitive-audit-skill/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── README.md
├── LICENSE                                          # MIT
├── CHANGELOG.md
├── Makefile                                         # `make plugin` builds dist/sharebird-competitive-audit-v*.zip
└── skills/
    └── sharebird-competitive-audit/
        ├── SKILL.md                                 # main instructions, the 6-step flow
        ├── references/
        │   ├── rubric.md                            # the three-filter decision criteria
        │   └── extraction-guide.md                  # auto-fill rules per column
        ├── scripts/
        │   ├── extract_artifact_text.py             # vendored from sharebird-launch-brief
        │   ├── fetch_google_doc.py                  # vendored
        │   ├── fetch_google_sheet.py                # vendored
        │   ├── ingest_inputs.py                     # vendored from sharebird-unicorn-canvas
        │   └── fill_competitive_audit.py            # writes JSON payload into a copy of the template
        └── templates/
            ├── competitive-audit-blank.xlsx         # 3-tab bundled template (Read me / Worked example / Blank template)
            └── competitive-audit-worked-example.xlsx
```

## Requirements

- Claude.app or Claude Code CLI
- Python 3 with `openpyxl` for XLSX output: `pip install openpyxl`
- macOS for PDF extraction (vendored `extract_artifact_text.py` uses `textutil`). Linux/Windows: convert PDFs to `.docx` first or paste excerpts.

## Scope

What's in:
- 6-step audit workflow with three-filter rubric
- WebSearch / WebFetch-based competitor expansion
- Pre-read pack generation per report
- Auto-fill of 9 audit columns from extracted PDF text
- Visual flag (orange fill) on the 3 human-judged columns
- Populated XLSX + Markdown briefing as output

What's out (could land in future versions):
- Hard read-gates that block output until per-row confirmation
- Auto-fill of design density / quote treatment / chart types (these stay human-judged by design)
- Automated crawl of Gartner / Forrester / IDC paywalled reports
- Live Google Sheets mirror with "Make a copy" CTA
- Per-industry rubric variants (SaaS / fintech / cybersecurity)
- Multi-batch aggregation across multiple audits

## Companion to

This skill is the operational companion to the Jeremy Hemsworth Sharebird playbook on building State-of-Product-style reports. It pairs with:

- The playbook itself (the narrative + framework)
- The diagram set (the visual aids)
- The `Jeremy-Hemsworth-Competitive-Audit.xlsx` template (this skill's bundled output format)
- Future: `sharebird-unicorn-canvas` for positioning, and future skills for question design + budget memos

## License

MIT. See [LICENSE](LICENSE).

## Acknowledgements

Built on the State-of-Product report playbook by Jeremy Hemsworth (Atlassian), captured by Sharebird. The audit framework — read every category-adjacent report, build the comparison page, prove the white space before you fund — is Jeremy's. This skill operationalizes it.
