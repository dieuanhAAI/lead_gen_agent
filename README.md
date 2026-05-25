# Lead Gen Agent

Claude Code agent that hunts recently funded companies, applies ICP and HQ filters, and exports a 15-column Excel file.

## What gets filtered (before export)

| # | Requirement |
|---|-------------|
| 1 | Funding within the **last 6 months** (or user window) |
| 2 | **ICP industry** (software-driven verticals) |
| 3 | HQ **not** in blacklist countries (see skill `references/filters.md`) |
| 4 | Verifiable **source URL** for the round |

After filtering, the agent runs **three enrichment sub-skills** (LinkedIn + careers) for company size, hiring, and tech-hub columns. These are not export gates unless you pass an extra filter (e.g. `≥3 jobs only`).

## Excel columns

1. Company name  
2. Website  
3. Linkedin Company URL  
4. Company Headquater  
5. Region  
6. Company size  
7. Industry  
8. Funding round  
9. Funding amount  
10. Funding date  
11. Company description  
12. Use of funds  
13. Source url (for funding info)  
14. Hiring  
15. Have tech people in popular tech hub?

## Usage (Claude Code)

```bash
cd lead_gen_agent
claude
```

Then:

```text
/lead-gen
/lead-gen SaaS 20
/lead-gen-search fintech 10 "exclude crypto"
```

| Invoke | Location |
|--------|----------|
| `/lead-gen` | `.claude/commands/lead-gen.md` |
| `/lead-gen-search` | `.claude/skills/lead-gen-search/SKILL.md` |

## Setup

```powershell
pip install -r requirements.txt
```

## Output files

- `output/leads_data.json` — filtered companies (agent-written)
- `output/leads_YYYYMMDD_HHMM.xlsx` — final Excel (created last)
- `output/rejected.json` — optional drops

## Manual Excel export

```powershell
python .claude/skills/lead-gen-search/scripts/export_excel.py output/leads_data.json output/leads_manual.xlsx
```

## Notes

- Research uses public web sources; amounts may be `undisclosed`, size may be blank.
| Sub-skill | Column |
|-----------|--------|
| `subskills/company-size` | Company size |
| `subskills/hiring-signal` | Hiring |
| `subskills/tech-hub` | Have tech people in popular tech hub? |

Shared: `references/linkedin-playbook.md`, `references/tech-hubs.md`.
