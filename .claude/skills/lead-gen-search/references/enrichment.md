# Enrichment phase (after filters, before JSON)

Run **after** a company passes all filters in [filters.md](filters.md). Enrichment improves columns 6, 14, and 15; it does **not** remove rows unless the user explicitly asked for hiring/hub gates.

## Sub-skills (read and apply per company)

| Column | Sub-skill | Path |
|--------|-----------|------|
| 6 Company size | lead-gen-company-size | [subskills/company-size/SKILL.md](../subskills/company-size/SKILL.md) |
| 14 Hiring | lead-gen-hiring-signal | [subskills/hiring-signal/SKILL.md](../subskills/hiring-signal/SKILL.md) |
| 15 Tech hub | lead-gen-tech-hub | [subskills/tech-hub/SKILL.md](../subskills/tech-hub/SKILL.md) |

Shared references:

- [linkedin-playbook.md](linkedin-playbook.md)
- [tech-hubs.md](tech-hubs.md)

## Order of operations

For each **qualified** company:

1. Ensure `Linkedin Company URL` is filled (resolve via playbook if blank).
2. Run all three sub-skills (parallel OK).
3. Merge results into the record object before writing `output/leads_data.json`.

Funding fields (columns 1–13) stay from step 3 discovery; only 6, 14, 15 are overwritten by enrichment when sub-skills return data.

## Quality bar

- Every non-empty enrichment field must cite evidence in the cell text (URLs allowed in Hiring column per hiring-signal format).
- Do not invent sizes, job counts, or hub cities.
- If LinkedIn is blocked, document fallbacks used in the column text.
