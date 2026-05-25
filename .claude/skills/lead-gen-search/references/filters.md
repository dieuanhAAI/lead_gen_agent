# Filters (apply before Excel schema)

Run in this order. Failed rows never reach `output/leads_data.json`.

## 1. Funding time window

- Default: round closed within **last 6 months** of run date.
- User may override via prompt (e.g. “last 3 months”).
- If only month is known, use `YYYY-MM`; note uncertainty in `Company description` if needed.
- **No verifiable funding in window → DROP** (do not export).

## 2. ICP industry

See [icp-industries.md](icp-industries.md). Classify **before** writing a record.

## 3. HQ blacklist

Drop companies headquartered in:

- India, Pakistan, Vietnam (competitor/origin geo)
- Russia, Belarus, Iran, North Korea (sanctioned/restricted)

Use HQ country from source; if ambiguous, drop rather than guess.

## 4. User filters

From `$industry`, `$extra-filters`, and prompt:

- Industry/vertical focus (narrows discovery, not a substitute for ICP)
- Region, stage, funding amount range
- Exclude list: if user references a prior batch, drop case-insensitive name matches from that file

## 5. Data integrity (hard)

- **Source url required** — column 13 must be a verifiable URL; no URL → DROP.
- **Never invent funding amounts** — use `undisclosed` when round is confirmed but amount is not published.
- **Never invent company size at filter time** — column 6 is filled in the **enrichment** step (LinkedIn sub-skill).

## 6. Deduplicate and sort

- Dedupe by company name (case-insensitive); keep most recent funding row.
- Sort: funding date descending, then amount descending (treat `undisclosed` as last within same date).

## Optional log

Append drops to `output/rejected.json`:

```json
{"company": "...", "failed": ["hq_blacklist"], "notes": "HQ: Bangalore, India"}
```

---

## Enrichment (not export gates by default)

After filtering, run [enrichment.md](enrichment.md) and sub-skills for columns **6, 14, 15** (LinkedIn + careers). These improve research quality; they do **not** drop rows unless `$extra-filters` says so (e.g. `≥3 jobs only`, `hub required`).

| Column | Sub-skill |
|--------|-----------|
| Company size | `subskills/company-size/SKILL.md` |
| Hiring | `subskills/hiring-signal/SKILL.md` |
| Have tech people in popular tech hub? | `subskills/tech-hub/SKILL.md` |

Still **not** in scope: decision-maker enrichment, outreach copy, appending to external CRM trackers.
