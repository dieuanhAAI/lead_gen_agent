# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Lead Generation Agent

Hunts recently funded companies (default: last 6 months), applies ICP and HQ filters, and exports a 15-column Excel file. Runs inside Claude Code via slash commands — no server, no database.

## Quick start

```text
/lead-gen                          # B2B SaaS/AI focus, 15 companies (defaults)
/lead-gen fintech 20               # fintech, 20 companies
/lead-gen-search AI 10 "B2B only"  # direct skill call with extra filter
```

## Setup

```bash
pip install -r requirements.txt    # only dependency: openpyxl >= 3.1.0
```

## Filters (before export — not careers/hub gates)

| # | Rule | Detail |
|---|------|--------|
| 1 | Funding in window | Round within user window (default: last 6 months) |
| 2 | ICP industry | Software-driven verticals per `references/icp-industries.md` |
| 3 | HQ blacklist | Drop HQ in India, Pakistan, Vietnam, Russia, Belarus, Iran, NK |
| 4 | Verifiable source | Column 13 URL required; no inventing amounts or headcount |

**Enriched (not gated by default):** columns 6, 14, 15 via LinkedIn-focused sub-skills after filtering — see `lead-gen-search/subskills/` and `references/enrichment.md`.

## Agent workflow (6 steps)

1. **Setup** — parse args; read filter/ICP/data-sources refs
2. **Discover** — funding roundups and press (2–3× target pool)
3. **Filter** — ICP, window, HQ, source URL; optional `output/rejected.json`
4. **Enrich** — sub-skills: company-size, hiring-signal, tech-hub (LinkedIn + careers)
5. **Build JSON** — `output/leads_data.json` per excel-schema.md
6. **Export + report** — Excel is the **last** step only

## Output files

- `output/leads_YYYYMMDD_HHMM.xlsx` — final export (15 columns, bold headers, frozen top row)
- `output/leads_data.json` — intermediate JSON
- `output/rejected.json` — optional drops with reason

## Excel column headers (exact — JSON keys must match)

1. `Company name`
2. `Website`
3. `Linkedin Company URL`
4. `Company Headquater` *(sic — keep this spelling)*
5. `Region`
6. `Company size`
7. `Industry`
8. `Funding round`
9. `Funding amount`
10. `Funding date`
11. `Company description`
12. `Use of funds`
13. `Source url (for funding info)`
14. `Hiring` — hiring-signal sub-skill (LinkedIn jobs + careers)
15. `Have tech people in popular tech hub?` — tech-hub sub-skill (LinkedIn people/jobs/posts)

See `.claude/skills/lead-gen-search/excel-schema.md` for formatting rules.

## Data integrity

- **Column 13 must be a verifiable URL** — no source, no export.
- Use `undisclosed` for unknown amounts; never invent figures or company size.
- Prefer primary sources (company blog, SEC/regulatory filings) over aggregators.

## Manual Excel export

```bash
python .claude/skills/lead-gen-search/scripts/export_excel.py output/leads_data.json output/leads_manual.xlsx
```

## Key files

| Path | Purpose |
|------|---------|
| `.claude/commands/lead-gen.md` | `/lead-gen` slash command |
| `.claude/skills/lead-gen-search/SKILL.md` | Workflow orchestration |
| `.claude/skills/lead-gen-search/references/icp-industries.md` | ICP list (only copy) |
| `.claude/skills/lead-gen-search/references/filters.md` | Gates + non-goals |
| `.claude/skills/lead-gen-search/references/data-sources.md` | Research sources |
| `.claude/skills/lead-gen-search/references/enrichment.md` | Sub-skill orchestration |
| `.claude/skills/lead-gen-search/subskills/*/SKILL.md` | Size, hiring, hub research |
| `.claude/skills/lead-gen-search/excel-schema.md` | Columns + JSON (post-enrichment) |
| `.claude/skills/lead-gen-search/scripts/export_excel.py` | JSON → Excel |
