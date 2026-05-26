---
name: sharebird-competitive-audit
description: Helps a PMM audit the competitive landscape before funding a state-of-X research report. Refines the report hypothesis against three filters (credibility / commercial interest / fresh take), expands the competitor list via web search, fetches accessible reports, prompts for upload when gated, structures a pre-read pack per report, and synthesizes a white-space matrix plus a populated audit XLSX. Companion to the Jeremy Hemsworth playbook on building State-of-Product-style reports. Trigger eagerly on phrases like "competitive audit", "audit competing reports", "should we do a state of report", "find category-adjacent reports", "research the landscape", "state of [topic] research", "what reports already exist on", "scope a research report", or anytime a PMM is deciding whether to fund a research-backed asset.
---

# Sharebird Competitive Audit

## Overview

Walk a PMM through Step 1 of the Jeremy Hemsworth playbook — the competitive audit — before any budget gets committed. The job is to prove there is room for the company to say something distinctive. Most PMMs skip this step because it's slow; this skill makes the slow read tractable without replacing it.

The skill's job is to handle what the LLM can genuinely accelerate (finding the reports, fetching what's downloadable, extracting structured fields once a PDF lands in the working folder, synthesizing the white-space matrix). The PMM's job remains the read — design density, quote treatment, and chart variety can only be judged with the eyes. This skill explicitly does not auto-fill those three columns; it flags them visually in the output XLSX so the PMM sees the holes.

Output: a populated XLSX saved to `~/Downloads/competitive-audit-{topic-slug}.xlsx` (a copy of the bundled three-tab template with the user's findings) plus a Markdown briefing in conversation that surfaces the top white-space cells, scores differentiation candidates against the three filters, and recommends the next action.

**Everything you need to run this skill is inline below.** The bundled `references/`, `scripts/`, and `templates/` subdirectories are accelerators when accessible (Claude Code CLI). For Cowork / web environments, work from this file alone.

---

## Step 1 — Hypothesis intake

Open with three quick questions in one turn:

> What report are you trying to build? Three quick things:
> 1. **Topic + intended title** (e.g., "State of Product Marketing 2026")
> 2. **Target reader** (e.g., "VP of PMM at $50M–$500M B2B SaaS")
> 3. **Your hunch about differentiation in one sentence** — what could this report say that the existing ones don't?

Wait for all three before proceeding. The hunch is the one that matters most — without it, the rest of the audit has no compass.

---

## Step 2 — Hypothesis refinement

Pressure-test the user's hunch against the three filters from the playbook. Run each filter as a single question; accept the user's answer; move to the next.

1. **Credibility** — *"Could you defend this with a real sample size and methodology? What sample + roles + regions would make the claim defensible?"*
2. **Commercial interest** — *"Does this tie to opportunity areas your company can actually sell against? Which products / segments?"*
3. **Fresh take** — *"Is this meaningfully different from the AI-heavy reports already in market? What's the one thing this report says that nothing else does?"*

If any filter fails (user can't articulate a defense), push back once with a specific concrete suggestion. Don't block — let the user proceed with a flagged hypothesis that the audit may sharpen or kill.

End this step with a one-line locked hypothesis. Quote it back to the user verbatim before moving on.

---

## Step 3 — Competitor seed + expansion

Ask the user for their seed list:

> What reports do you already know about in this space? List 3–5 — competitor reports, community reports (Product Led Alliance, Pavilion, Mind the Product, etc.), analyst pubs (Gartner, Forrester, IDC), alliance reports.

Then expand via `WebSearch`. Run these query patterns:
- `"state of [topic]" report site:pdf`
- `"[topic] benchmarks" report 2024 OR 2025`
- `"[topic] survey" research`
- `"[topic] community report"`
- `"[topic] analyst" Gartner OR Forrester OR IDC`

For each result, capture: report name, publisher, year, URL, gated?

Cross-reference with category-adjacent sources the user might miss:
- **Community alliances** for the target audience (PLA for product; Pavilion for B2B marketing/sales; CMC for B2B marketing; etc.)
- **Top vendor competitors' resource pages** — visit and look for /reports or /research
- **Analyst gated reports** — name them even though they require the user's existing subscription

Present a combined list to the user, separated into:
1. **Already on your list** (the seed)
2. **Found via search** (new candidates)
3. **Worth checking** (your seed didn't include these — confirm or skip)

Have the user confirm the final list (typically 5–8 reports after de-dupe and relevance filtering).

**Optional augmentation:** If the MKT1 MCP tools are present in this session (`mkt1_competitive_research`, `mkt1_company_overview`), use them to enrich the publisher metadata. Don't depend on them — baseline workflow uses WebSearch only.

---

## Step 4 — Acquisition

For each confirmed report:

1. **Try WebFetch** on the landing page or PDF URL. If the URL returns the PDF content directly, extract text and save to the working folder. If the URL is a landing page with a download button, scrape the actual PDF link and try again.
2. **If gated** (registration form, paywall, "request access"): instruct the user explicitly:
   > **[Report name]** is gated. Steps:
   > 1. Register at [URL] using your work email
   > 2. Download the PDF
   > 3. Drop it in your working folder (any filename is fine — save as `.pdf`, `.docx`, or `.md` if you have an extracted version)
   > 4. Tell me when it's there and I'll continue
3. **If unreachable** (404, dead link, takedown): flag in the row as `Source unreachable` and move on.

Once files are in the working folder, run `scripts/ingest_inputs.py --working-folder <path>` (or do the equivalent inline if scripts unreachable) to extract text via the bundled `extract_artifact_text.py`. PDF extraction is macOS-only (`textutil`); Linux/Windows users hitting a PDF should convert to `.docx` first or paste excerpts.

Track per-report status: `auto-fetched` / `user-uploaded` / `unreachable`. Show this status table back to the user before proceeding to extraction.

---

## Step 5 — Per-report extraction with visual flags

For each report whose text is now in context, fill in the audit row. Apply this discipline EXPLICITLY:

| Column | Auto-fill | How |
|---|---|---|
| Report name | ✅ yes | Cover, filename |
| Publisher | ✅ yes | Cover, footer |
| Year | ✅ yes | Cover, methodology |
| Respondent count | ✅ yes | Methodology section ("we surveyed N…") |
| Roles covered | ✅ yes | Demographics section |
| Regions / countries | ✅ yes | Methodology section |
| Top 3 themes | ✅ yes | Table of contents, section headers |
| Survey question count | ⚠️ partial | Count survey questions across sections; mark uncertain if hard to tell |
| **Design density** | **❌ NO** | Requires visual judgment — leave as `[Read & confirm]` |
| **Quote treatment** | **❌ NO** | Requires visual judgment — leave as `[Read & confirm]` |
| **Chart types** | **❌ NO** | Requires visual judgment — leave as `[Read & confirm]` |
| Page count | ✅ yes | PDF metadata or last page number |
| Differentiation opportunity | ⚠️ deferred | Filled at synthesis step (Step 6), post-read |

The three "❌ NO" columns are hard-coded — never guess. The output XLSX renders these cells with orange fill so the user sees them as holes.

For columns marked "✅ yes": cite the source location in your explanation back to the user (e.g., "respondent count = 1,247 from methodology section, page 92"). If you can't find the field, write `Not stated` — never invent.

For "Survey question count" (⚠️ partial): if uncertain, write the number with a tilde (`~24`) and flag in your summary.

### Pre-read pack per report

After extracting fields, produce a short Markdown pre-read pack for each report. This is the key move that addresses the "PMMs should still read the reports" risk — the AI structures the read, doesn't replace it.

Pre-read pack format:

```
## Pre-read: [Report name]

**Quick stats** (auto-extracted)
- Publisher · Year · Pages · Respondent count · Roles · Regions

**Read for these three visual columns** (the skill deliberately doesn't auto-fill):
- **Design density** — flip to pp. X–Y to assess. Look for full-page treatments, callouts, page-level annotations vs. plain text.
- **Quote treatment** — count quotes in the first 3 sections. None / sparse / heavy?
- **Chart types** — pp. X–Y are the densest. Basic bars / mixed / advanced (cross-tabs, distributions)?

**Hypothesis-relevant excerpts** (against your locked hypothesis: "[hypothesis]")
- [2–4 direct quotes or section pointers from the report that bear on the user's differentiation hunch]

**Estimated read time:** ~N min (based on page count + relevance)
```

Present all pre-read packs to the user at once. They can read in parallel or sequentially.

---

## Step 6 — Synthesis

Once the user has read the reports (or chosen not to — the visual flags will show the holes either way), collect the user's confirmed values for the three visual columns and any corrections to auto-filled rows. Then:

1. **Build the JSON payload** matching the shape expected by `scripts/fill_competitive_audit.py`:

```json
{
  "topic_slug": "state-of-product-2026",
  "hypothesis": "[Verbatim from Step 2]",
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
    },
    ...
  ],
  "your_planned_report": {
    "report_name": "[Your planned report — short name]",
    "publisher": "[Your company]",
    "year": 2026,
    "respondent_count": 2000,
    "roles_covered": "broader role mix (PM + designer + eng lead + analyst)",
    "regions": "Global, EU-heavy",
    "top_themes": "AI · confidence · self-perception · future of role",
    "question_count": 25,
    "design_density": "Heavy",
    "quote_treatment": "Heavy",
    "chart_types": "Mixed (cross-tabs by region/role)",
    "page_count": 100,
    "differentiation_opportunity": "Larger sample + broader roles + emotional layer + company POV"
  },
  "output_path": "~/Downloads/competitive-audit-{topic-slug}.xlsx"
}
```

2. **Produce the XLSX.** Use whichever path works:
   - **Path A — bundled script:** `python3 scripts/fill_competitive_audit.py --input <payload.json>`. Copies `templates/competitive-audit-blank.xlsx`, writes rows into the Worked example tab, applies orange fill to any cell containing `[Read & confirm]`, saves to `output_path`.
   - **Path B — inline script** (Cowork / unreachable scripts): write a fresh openpyxl script in conversation using the cell map below.

   Cell map (Worked example tab) — headers at row 4, data starts at row 5:

   | Field | Column letter |
   |---|---|
   | Report name | A |
   | Publisher | B |
   | Year | C |
   | Respondent count | D |
   | Roles covered | E |
   | Regions / countries | F |
   | Top 3 themes | G |
   | Survey question count | H |
   | Design density | I |
   | Quote treatment | J |
   | Chart types | K |
   | Page count | L |
   | Differentiation opportunity | M |

3. **Emit a Markdown briefing** in conversation, structured as:

   - **Top 3 white-space cells** — where every competing report leaves a gap. Cite which reports lack what.
   - **Differentiation candidates** — 2–3 hypothesis refinements that would survive the audit, each scored against the three filters (credibility / commercial interest / fresh take) with ✅ / ⚠️ / ❌.
   - **Recommended next action** — typically: "Read these specific sections of report X to confirm Y before locking your survey questions" OR "Your hypothesis survives the audit — move to Step 2 of the playbook: decide what to own and what to outsource."
   - **Reports left unread** — if any rows still have `[Read & confirm]` cells, list them with the page numbers from the pre-read pack so the user can come back to them.

4. **Tell the user where the XLSX landed:** `~/Downloads/competitive-audit-{topic-slug}.xlsx`.

---

## Inline Rubric — the three filters

Use this rubric whenever pressure-testing the hypothesis OR a differentiation opportunity. Push back specifically; never block.

### Filter 1 — Credibility

**Job.** The report has to be defensible to skeptical readers (and ultimately to analysts who might cite it).

**Pressure-test questions.**
1. What's the smallest sample size where this finding is statistically meaningful?
2. Is the methodology cleanly explicable in two sentences?
3. Are the respondents clearly the people the claim is about? (PMs? Product team? CXOs?)
4. If a competing report ran the same survey, would it likely get the same result? If yes, the claim is structural (good). If no, your sample may be biased.

**Common mistakes.** Claiming a finding from a 50-respondent sample. Mixing roles (PM + designer + eng leader as "product team") without sub-cuts. Reusing methodology language from a vendor-sponsored report without questioning it.

### Filter 2 — Commercial interest

**Job.** The report has to tie to opportunity areas your company can actually sell against.

**Pressure-test questions.**
1. If a sales rep reads the report, can they name the product or service they would propose afterwards?
2. Does the finding line up with how your company already pitches in market? Or is it orthogonal?
3. Could the finding survive the test of being too narrow (too tied to one product line) or too broad (true of every report)?

**Common mistakes.** Building a "thought leadership" report that doesn't connect to a sale. Conversely, building a report so branded it reads like a sales deck.

### Filter 3 — Fresh take

**Job.** The report has to say something the existing reports don't.

**Pressure-test questions.**
1. Strip every product / company word from the hypothesis. Does it still read as a distinct claim?
2. Could you summarize the existing reports in one sentence? If yes, what does your sentence add?
3. If you read your hypothesis aloud to a practitioner in this space, would they say "interesting" or "we've heard that"?

**Common mistakes.** Re-reporting the same AI / collaboration / tooling themes the market is saturated with. Confusing "we have more data" with "we have a different claim" — bigger sample is necessary but not sufficient.

---

## Optional bundled files (use if accessible)

- `templates/competitive-audit-blank.xlsx` — three-tab source template (Read me / Worked example / Blank template).
- `templates/competitive-audit-worked-example.xlsx` — same source, includes the playbook-derived worked example.
- `references/rubric.md` — long-form version of the three filters above, for environments that prefer file references.
- `references/extraction-guide.md` — the per-column auto-fill rules in detail.
- `scripts/fill_competitive_audit.py` — JSON-payload writer (Path A above).
- `scripts/ingest_inputs.py` + extractors — auto-detect PDFs/Docs/Sheets in the working folder.

## What stays out of v1

- Hard read-gates that block final output until the user confirms per-report reading. (Visual flag only — user can ship with holes.)
- Auto-filling design density / quote treatment / chart types. These stay human-judged.
- Crawling analyst paywalls (Gartner / Forrester) automatically. User has to surface those manually.
- Live Google Sheets mirror. v1 is XLSX-only.
- Per-industry rubric variants (SaaS / fintech / cybersecurity / etc.). v1 is generic.
- Multi-batch aggregation across multiple audits. Each run is one report's audit.
