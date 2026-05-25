---
name: lead-gen-hiring-signal
description: >-
  Enriches lead-gen Excel column "Hiring" by counting open roles on LinkedIn
  Jobs and company careers pages (prefer remote-friendly eng/product roles).
  Use during lead-gen-search enrichment or when user asks for hiring signals.
parent: lead-gen-search
---

# Hiring signal enrichment

Fills **column 14 — Hiring**. Not an export gate unless the parent run explicitly requires ≥3 roles.

## Input (per company)

- `Company name`
- `Website`
- `Linkedin Company URL`

## Workflow

1. Read [linkedin-playbook.md](../../references/linkedin-playbook.md).
2. **LinkedIn Jobs** — search company’s open listings:
   - From company page → Jobs tab, or
   - `site:linkedin.com/jobs "{Company name}"` (add `engineer OR developer OR product OR design` if list is huge)
3. **Careers page** — on `Website`: `/careers`, `/jobs`, or detect Greenhouse/Lever/Ashby/Workday links from homepage/footer.
4. Count **active** listings only (ignore “closed”, “filled”, archived).
5. Classify **remote-friendly**: title or location contains `remote`, `hybrid`, `distributed`, `anywhere`, or country-agnostic.

## Output format (exact pattern)

```text
{N} open roles ({M} remote-friendly); careers: {careers_url_or_NA}; LinkedIn jobs: {linkedin_jobs_url_or_NA}; e.g. {Title1}, {Title2}, {Title3}
```

Examples:

```text
8 open roles (5 remote-friendly); careers: https://acme.com/careers; LinkedIn jobs: https://www.linkedin.com/company/acme/jobs; e.g. Senior Backend Engineer, Staff PM, DevOps Lead
```

```text
3 open roles (1 remote-friendly); careers: N/A; LinkedIn jobs: https://www.linkedin.com/jobs/search?f_C=12345; e.g. Frontend Engineer, Account Executive, SDR
```

- `{N}` = total active roles counted (LinkedIn + careers **deduped** by title if same role on both).
- If only one source available, count that source and note the other as `N/A`.
- Sample **2–4 real job titles** from listings.
- If funding article already mentions hiring plans, **prepend** briefly: `Press: plans to double engineering team; ` then the counts above.

## Rules

- Prefer engineering, product, design, data roles in examples when the company is software ICP.
- Do not claim remote count without evidence in the listing.
- If **0** active roles found after checking both LinkedIn and careers → `0 open roles found (checked LinkedIn + careers {date}); careers: {url}`.
- Never invent titles — only titles visible in sources.

## Optional signal (internal)

Flag `hiring_3plus: true/false` for parent agent if ≥3 active roles (parent decides whether to gate).
