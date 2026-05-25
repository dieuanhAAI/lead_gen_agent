---
name: lead-gen-tech-hub
description: >-
  Enriches lead-gen Excel column "Have tech people in popular tech hub?" using
  LinkedIn people/jobs/posts and careers pages for India, Philippines,
  Malaysia, Thailand, Vietnam. Use during lead-gen-search enrichment.
parent: lead-gen-search
---

# Tech hub enrichment

Fills **column 15 — Have tech people in popular tech hub?** Not an export gate.

## Input (per company)

- `Company name`
- `Website`
- `Linkedin Company URL`

## Reference

Read [tech-hubs.md](../../references/tech-hubs.md) for countries, cities, and Yes/Likely/No rules.

## Workflow

1. Read [linkedin-playbook.md](../../references/linkedin-playbook.md).
2. For each hub country (India, Philippines, Malaysia, Thailand, Vietnam), run targeted checks:
   - LinkedIn: people associated with company + hub location + engineering keywords
   - LinkedIn jobs: listings in hub city or “{country} remote” for eng roles
   - LinkedIn company **Posts** (last 12 months): office, R&D, engineering center in hub
   - Website careers/about: hub office or “engineering in {city}”
3. Tally strongest hubs; pick best label per tech-hubs.md.

## Output format (required structure)

```text
{Yes|Likely|No} — {Country} ({City}): {evidence}; {optional second hub}
```

Examples:

```text
Yes — India (Bangalore): 14 LinkedIn engineering profiles with Bangalore location; 3 open roles India-remote
```

```text
Likely — Vietnam (Ho Chi Minh City): 2 LinkedIn SWE profiles; careers page mentions APAC engineering hub
```

```text
No — checked LinkedIn people/jobs and careers site; no engineering presence in target hubs
```

```text
Yes — Philippines (Manila): 6 eng profiles; Malaysia (Kuala Lumpur): 2 eng profiles; LinkedIn jobs: 1 Penang-based QA lead
```

## Rules

- Must name **country and city** (or “India-remote” when jobs are country-level).
- List **evidence type** (profiles, jobs, post, careers page) — not vague “has offshore team”.
- Do not use sales/CS-only staff in hub to claim engineering presence.
- If only non-engineering staff in hub → `Likely` at most, or `No` for engineering hub claim.
- Blank only when sources are unreachable after reasonable search; prefer `No` with “unable to confirm on LinkedIn (login wall)” over guessing.

## Optional signal (internal)

`tech_hub: yes | likely | no` for parent scoring — parent does not drop rows on `no` by default.
