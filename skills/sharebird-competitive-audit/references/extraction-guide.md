# Extraction guide — what the LLM auto-fills vs. what needs human eyes

The skill's job is to accelerate the audit, not replace the read. This guide sets the contract for which columns get auto-filled and which stay human-judged.

## Auto-fillable columns (the LLM reads PDF text and extracts directly)

| Column | Source in the PDF |
|---|---|
| Report name | Cover page, document title, filename |
| Publisher | Cover page, footer, methodology section |
| Year | Cover page, methodology section, edition notation |
| Respondent count | Methodology section — "we surveyed N…" |
| Roles covered | Demographics section, methodology section |
| Regions / countries | Methodology section, demographics charts |
| Top 3 themes | Table of contents, section headers |
| Page count | PDF metadata or last page number |

Cite the source location in the LLM's response (e.g., "Respondent count = 1,247 from methodology section, page 92"). If the field cannot be found, write `Not stated` — never invent.

## Partial / uncertain columns

| Column | When uncertain |
|---|---|
| Survey question count | Some reports don't enumerate questions explicitly. Count from sections; mark with tilde (`~24`) if uncertain. |

## Human-judged columns (NEVER auto-filled)

These three columns require visual judgment of the PDF. The skill writes `[Read & confirm]` in each and renders the cell with orange fill in the output XLSX:

| Column | Why it requires eyes |
|---|---|
| Design density | Light / Standard / Heavy. Page-level treatment — callouts, annotations, pop-outs — only visible visually. |
| Quote treatment | None / Sparse / Heavy. Quote frequency + placement only visible when scanning pages. |
| Chart types | Basic bars / Mixed / Advanced. Variety of chart formats only visible visually. |

## Deferred-to-synthesis column

| Column | When filled |
|---|---|
| Differentiation opportunity | After the user has read the reports and confirmed the three human-judged columns. The synthesis step (Step 6) cross-references all rows to surface white-space cells. |

## The contract with the user

Be explicit: when you present the auto-filled fields, name which columns are visually flagged and which deferred to synthesis. The user has to know what's left to do. Example phrasing:

> I've auto-extracted 9 fields for each report from the PDF text. Three columns (Design density, Quote treatment, Chart types) are deliberately left as `[Read & confirm]` — those require your eyes. The Differentiation opportunity column will be filled in Step 6 once you've read the reports and confirmed the visual columns.

## When the LLM should refuse to extract

- If the PDF text is empty or garbled (failed OCR), flag the row as `Source unreadable — please convert to .docx or paste excerpts`.
- If the user uploaded the wrong file (e.g., a marketing one-pager instead of the research report), flag and ask for the right file.
- If the methodology section is missing entirely, mark respondent count / roles / regions as `Not stated` and warn the user — the report may not be credibly comparable.
