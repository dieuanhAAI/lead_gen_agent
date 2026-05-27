---
name: lead-gen-search
description: >-
  Hunts recently funded companies (6 mo default), ICP + HQ filters, enriches
  company size, hiring, and tech-hub via LinkedIn-focused sub-skills (lead-gen-company-size,
  lead-gen-hiring-signal, lead-gen-tech-hub),
  then exports 15-column Excel. Use for /lead-gen, lead gen, or funded prospect
  research with Excel output.
when_to_use: >-
  User runs /lead-gen or /lead-gen-search, or asks for recently funded companies
  with structured Excel/lead export.
argument-hint: "[industry] [max-companies] [extra-filters]"
arguments:
  - industry
  - max-companies
  - extra-filters
disable-model-invocation: true
context: fork
agent: general-purpose
shell: powershell
---

# Lead generation search

Funding-led research: discover → **filter** → **enrich (sub-skills)** → JSON → **Excel last**.

## Required reading

**Before discovery**

1. [references/filters.md](references/filters.md)
2. [references/icp-industries.md](references/icp-industries.md)
3. [references/data-sources.md](references/data-sources.md)

**Before enrichment**

4. [references/enrichment.md](references/enrichment.md)
5. Sub-skills (per company, can run in parallel):
   - [subskills/company-size/SKILL.md](subskills/company-size/SKILL.md)
   - [subskills/hiring-signal/SKILL.md](subskills/hiring-signal/SKILL.md)
   - [subskills/tech-hub/SKILL.md](subskills/tech-hub/SKILL.md)
6. [references/linkedin-playbook.md](references/linkedin-playbook.md)

**Before JSON / Excel**

7. [excel-schema.md](excel-schema.md)

## Arguments

| Arg | Default |
|-----|---------|
| `$industry` / `$0` | All ICP industries |
| `$max-companies` / `$1` | **15** |
| `$extra-filters` / `$2` | none |

Empty `$ARGUMENTS` → **B2B SaaS / AI** discovery focus, **15** companies.

## Workflow

```
Lead gen progress:
- [ ] 1. Setup
- [ ] 2. Discover funding candidates (2–3× target)
- [ ] 3. Filter (icp, window, hq, source url)
- [ ] 4. Enrich columns 6, 14, 15 (sub-skills + LinkedIn)
- [ ] 5. Build output/leads_data.json
- [ ] 5.5. Validate URLs (website, LinkedIn, source)
- [ ] 6. Export Excel + report
```

### Step 1 — Setup

- Run date = today; funding window = **6 months** unless overridden.
- Create `output/` if missing.
- Read filters, ICP, data-sources (not excel-schema yet).

### Step 2 — Discover

Per [data-sources.md](references/data-sources.md). Pool **2–3×** `$max-companies`.

### Step 3 — Filter

Per [filters.md](references/filters.md). For survivors capture funding + firmographics:

- Columns 1–5, 7–13 from funding sources
- Resolve **Linkedin Company URL** when possible (needed for enrichment)
- Leave 6, 14, 15 empty or funding-article stubs only

Stop at `$max-companies` qualified rows.

### Step 4 — Enrich (sub-skills)

Read [enrichment.md](references/enrichment.md). For **each** qualified company:

| Step | Sub-skill | Sets column |
|------|-----------|-------------|
| A | [company-size](subskills/company-size/SKILL.md) | `Company size` |
| B | [hiring-signal](subskills/hiring-signal/SKILL.md) | `Hiring` |
| C | [tech-hub](subskills/tech-hub/SKILL.md) | `Have tech people in popular tech hub?` |

Use [linkedin-playbook.md](references/linkedin-playbook.md) for all three. Run A/B/C in parallel when possible.

Enrichment does **not** drop rows for weak hiring or hub signals unless `$extra-filters` explicitly requires it (e.g. `≥3 jobs only`).

### Step 5 — Build JSON

Per [excel-schema.md](excel-schema.md) → `output/leads_data.json`.

### Step 5.5 — Validate URLs

Run the URL validator on `output/leads_data.json` before export. This checks every
non-blank URL in three columns per row and enforces data integrity:

| Column | Failure action |
|--------|---------------|
| `Website` | Clear the field; keep the row; log a warning |
| `Linkedin Company URL` | Clear the field; keep the row; log a warning |
| `Source url (for funding info)` | **Drop the row** (required field) |

```powershell
python "${CLAUDE_SKILL_DIR}/scripts/validate_urls.py" output/leads_data.json
```

- The script overwrites `output/leads_data.json` in place with only the passing rows.
- Exit code `0` → all source URLs valid, proceed to Step 6.
- Exit code `1` → some rows were dropped; report which companies were removed and why before proceeding.
- Exit code `2` → usage / file error; stop and fix the issue.

### Step 6 — Export Excel (last)

```powershell
python "${CLAUDE_SKILL_DIR}/scripts/export_excel.py" output/leads_data.json "output/leads_$(Get-Date -Format 'yyyyMMdd_HHmm').xlsx"
```

### Step 7 — Report

- Qualified vs target; output path
- Enrichment coverage: % with size, hiring count, hub Yes/Likely
- Drops by filter reason
- 3–5 samples with funding source URL + hiring/hub one-liner

## Rules

- Filters before enrichment; Excel **only** in step 6.
- Column 13 URL required; never invent funding amounts.
- **Company Headquater** spelling is fixed (column 4).

## File map

| Path | Role |
|------|------|
| `references/filters.md` | Export gates |
| `references/enrichment.md` | Sub-skill orchestration |
| `references/linkedin-playbook.md` | LinkedIn + fallbacks |
| `references/tech-hubs.md` | Hub geography |
| `subskills/*/SKILL.md` | Size, hiring, hub research |
| `excel-schema.md` | 15 columns |
| `scripts/validate_urls.py` | URL health check (step 5.5) |
| `scripts/export_excel.py` | JSON → xlsx |
