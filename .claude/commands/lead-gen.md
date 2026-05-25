---
description: >-
  Hunt recently funded companies (6 mo default), ICP + HQ filters, 15-column Excel.
  Enriches size, hiring, and tech-hub via LinkedIn sub-skills after funding filters.
argument-hint: "[industry] [max-companies] [extra-filters]"
disable-model-invocation: true
context: fork
---

Run the **lead-gen-search** skill for this request.

Arguments: `$ARGUMENTS`

1. Load and follow `.claude/skills/lead-gen-search/SKILL.md` completely.
2. Read `references/filters.md`, `icp-industries.md`, `data-sources.md` before filtering.
3. Run enrichment sub-skills per `references/enrichment.md` (company-size, hiring-signal, tech-hub).
4. Apply [excel-schema.md](.claude/skills/lead-gen-search/excel-schema.md) when building JSON; export Excel last.
5. Deliver `output/leads_*.xlsx` and a short summary (counts, enrichment coverage, sample URLs).

If arguments are empty, default to **B2B SaaS / AI** discovery focus and **15** companies.
