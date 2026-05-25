# LinkedIn research playbook (enrichment sub-skills)

Use for **enrichment only** — never drop a row because LinkedIn is missing or inconclusive.

## Resolve company page first

1. Use `Linkedin Company URL` from the record if present.
2. Else search: `site:linkedin.com/company "{Company name}"` (+ website domain if ambiguous).
3. Confirm slug matches website brand; if multiple matches, prefer URL on company site footer.

## What to fetch

| Signal | Where on LinkedIn | Fallback |
|--------|-------------------|----------|
| Size range | Company page → “X employees” / About | Funding article, Crunchbase snippet |
| Open jobs | Company page → Jobs; or `site:linkedin.com/jobs "{company}"` | Careers page (`/careers`, Greenhouse, Lever, Ashby) |
| Hub talent | People tab; search `"{company}" engineer India` etc. | Jobs mentioning hub country; company posts |

## Search query templates

```
site:linkedin.com/company "{company_name}"
site:linkedin.com/jobs "{company_name}" engineer OR developer OR product
site:linkedin.com/company "{company_name}" "{hub_city}"
"{company_name}" linkedin company size employees
```

## Evidence rules

- Cite **what you saw** and **where** (URL + date if visible).
- Ranges must map to allowed buckets in [company-size skill](../subskills/company-size/SKILL.md).
- Do not count internships unless majority of listings are intern-only.
- Paywalled LinkedIn: use search snippets and public job URLs; mark `(snippet estimate)` when range is indirect.
- Never invent headcount integers — use LinkedIn’s displayed **range** only.

## Parallelization

For each qualified company, you may run company-size, hiring-signal, and tech-hub lookups in parallel, then merge into one record.
