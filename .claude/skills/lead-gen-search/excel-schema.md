# Excel output schema

Use **after** filters ([filters.md](references/filters.md)) and enrichment ([enrichment.md](references/enrichment.md)).

Output: `output/leads_YYYYMMDD_HHMM.xlsx`

## Required columns (exact headers)

| # | Column header | Content rules |
|---|---------------|---------------|
| 1 | Company name | Official or brand name |
| 2 | Website | Root URL `https://...` |
| 3 | Linkedin Company URL | Full URL — resolve before enrichment if missing |
| 4 | Company Headquater | City, country |
| 5 | Region | US, EU, UK, ANZ, APAC, etc. |
| 6 | Company size | Bucket from [company-size sub-skill](subskills/company-size/SKILL.md); blank if unverified |
| 7 | Industry | ICP bucket — [icp-industries.md](references/icp-industries.md) |
| 8 | Funding round | seed, Series A/B/C, growth, … |
| 9 | Funding amount | `$12M` or `undisclosed` |
| 10 | Funding date | `YYYY-MM-DD` or `YYYY-MM` |
| 11 | Company description | 1–3 sentences |
| 12 | Use of funds | From funding article |
| 13 | Source url (for funding info) | **Required** verifiable URL |
| 14 | Hiring | Format from [hiring-signal sub-skill](subskills/hiring-signal/SKILL.md) |
| 15 | Have tech people in popular tech hub? | Format from [tech-hub sub-skill](subskills/tech-hub/SKILL.md) |

## JSON example

```json
[
  {
    "Company name": "Acme Inc",
    "Website": "https://acme.com",
    "Linkedin Company URL": "https://www.linkedin.com/company/acme",
    "Company Headquater": "London, UK",
    "Region": "UK",
    "Company size": "51-200",
    "Industry": "IT - SaaS [HR]",
    "Funding round": "Series A",
    "Funding amount": "$15M",
    "Funding date": "2026-02",
    "Company description": "...",
    "Use of funds": "Product development and EU expansion",
    "Source url (for funding info)": "https://techcrunch.com/...",
    "Hiring": "8 open roles (5 remote-friendly); careers: https://acme.com/careers; LinkedIn jobs: https://www.linkedin.com/company/acme/jobs; e.g. Senior Backend Engineer, Staff PM",
    "Have tech people in popular tech hub?": "Yes — India (Bangalore): 12 LinkedIn engineering profiles; 2 India-remote eng jobs"
  }
]
```

## Export (final step)

```powershell
python .claude/skills/lead-gen-search/scripts/export_excel.py output/leads_data.json output/leads_YYYYMMDD_HHMM.xlsx
```
