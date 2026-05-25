---
name: lead-gen-company-size
description: >-
  Enriches lead-gen Excel column "Company size" using LinkedIn company page
  employee ranges, with press/Crunchbase fallback. Use when lead-gen-search
  needs company headcount bands, or user asks to research company size for
  funded prospects.
parent: lead-gen-search
---

# Company size enrichment

Fills **column 6 — Company size** for one company record. Not an export gate.

## Input (per company)

- `Company name`
- `Website`
- `Linkedin Company URL` (optional but strongly preferred)

## Allowed values (exact)

`1-10` | `11-50` | `51-200` | `201-500` | `501-1000` | `1000+`

Map LinkedIn’s displayed range to the **closest** bucket above. Examples:

| LinkedIn shows | Write |
|----------------|-------|
| 2-10 employees | `1-10` |
| 11-50 employees | `11-50` |
| 51-200 employees | `51-200` |
| 201-500 | `201-500` |
| 501-1,000 | `501-1000` |
| 1,001-5,000 or 5,001+ | `1000+` |

## Workflow

1. Read [linkedin-playbook.md](../../references/linkedin-playbook.md).
2. Open or search LinkedIn company page for `Company name` / URL.
3. Record the **employee range shown on the company page** (not a guess from logos or posts).
4. If LinkedIn unavailable, try:
   - Funding or press article stating team size
   - `"{company}" employees headcount` with snippet citing a number range
5. If no defensible range → return **empty string** `""` (do not invent).

## Output

Return only the bucket string for the parent agent to set on `Company size`.

Optional internal note (do not put in Excel unless no bucket found):

```text
source: LinkedIn company page https://linkedin.com/company/... — "51-200 employees"
```

## Rules

- Never output a raw integer (e.g. `127`) — buckets only.
- If sources conflict, prefer **current LinkedIn company page** over old press.
- Snippet-only estimate: use bucket only if snippet explicitly states a LinkedIn-style range; else leave blank.
