---
name: smartdev-prospect-research
description: "Hunt recently-funded companies for SmartDev sales pipeline. Use whenever the user asks to find recently-funded companies, raised funding rounds, build a funding tracker, research funded prospects, or any variation of 'tìm công ty funded gần đây', 'find funded companies', 'research funding rounds', 'list công ty vừa raise', 'research startups funded last X months'. Also triggers when the user mentions SmartDev, funding research, prospect funding signals, or references the targeted clients tracker — even if they don't explicitly say 'research' or 'skill'. The skill's job is narrow on purpose — hunt funding signals only, filter by SmartDev ICP industries, and return a structured CSV. The user does hiring/decision-maker/messaging research themselves."
---

# SmartDev Prospect Funding Research

This skill does ONE thing well: hunt companies that raised funding in the last 6 months (or other window the user specifies), filter by ICP (geo + industry), and return a clean CSV. The user takes it from there to qualify hiring signals, find decision makers, and write outreach manually.

## What this skill does NOT do

To keep results sharp, this skill explicitly does NOT do:

- Hiring signal checks (careers page scraping, job board cross-checks)
- New-product detection
- Offshore-team checks
- Decision maker enrichment
- Outreach message generation
- Appending to the tracker Excel file

If the user wants those things, that's a separate manual step they handle themselves with Sales Navigator, LinkedHelper, etc.

## When to use this skill

- "Tìm SaaS Fintech vừa raise funding 6 tháng gần đây"
- "Research công ty Series A/B Healthcare ở EU funded recently"
- "List funded startup [region/industry] last 3 months"
- "Hunt funding signals cho prospect list"
- Any prospect-research request where SmartDev context is implied

## ICP — Industries IN scope

SmartDev is a Vietnam-based outsource development firm. The ICP focuses on software-driven companies that genuinely need full-stack/web/mobile/AI app development talent. ALWAYS apply this filter — drop companies outside ICP at extraction time.

**ICP industries (KEEP):**
1. **IT / SaaS** — any B2B SaaS sub-vertical
2. **Fintech** — Banking, Payments, Lending, InsurTech, RegTech, WealthTech, CryptoCard/exchange products with software focus
3. **Healthtech / Digital Health** — telehealth, EHR/EMR SaaS, clinical workflow, patient apps (NOT biotech wet-lab, drug discovery, lab research)
4. **E-commerce / Retail Tech** — marketplaces, D2C platforms, retail SaaS, POS
5. **Edtech** — LMS, learning platforms, AI tutoring
6. **HR Tech / Future of Work** — recruiting, payroll, workforce ops, employee benefits
7. **Proptech / Real Estate Tech**
8. **Applied AI / ML Software** — agent platforms, vertical AI, AI tooling, MLOps (NOT AI hardware/chips/wafer/quantum)
9. **Marketing Tech / Sales Tech / CRM**
10. **Logistics / Supply Chain Tech** — software, network platforms (NOT pure hardware fleet)
11. **Travel / Mobility Tech** — booking, fleet SaaS, micromobility software

**Non-ICP (DROP at extraction time):**
- Pure biotech / pharma / drug discovery / lab research
- Defense tech / military hardware / weapons
- Space tech / satellites / launch / aerospace hardware
- Quantum computing / semiconductor / chip design / photonics manufacturing
- Pure deep tech research (materials, fusion, etc.)
- Energy hardware (nuclear, hydrogen electrolysers, solar HW, batteries HW)
- Climate/clean energy with hardware focus
- Robotics hardware (vs. robotics software/AI)
- Pure crypto/blockchain protocols (KEEP fintech-adjacent crypto SaaS)
- Gaming hardware / VR hardware
- Manufacturing hardware

**Edge cases:**
- If a company sits on the boundary (e.g. "AI robotics" — is it the SW stack or the robot?), default to KEEP if there is a clear software product team. Default to DROP if the value prop is purely physical/hardware.
- "Climate tech SaaS" (carbon accounting, ESG software) → KEEP under SaaS.
- "Healthcare AI" doing clinical SW workflow → KEEP. Doing protein folding → DROP.

## Required reading before starting

If present, read these reference files into context:

1. `references/icp-and-triggers.md` — Authoritative ICP rules. If file exists, defer to it over the embedded list above.
2. `references/data-sources.md` — Where to hunt funding by region.
3. `references/output-format.md` — Reference for column conventions.

If reference files are missing (older skill versions may have only SKILL.md), use the embedded ICP list above.

## Workflow

### Step 1 — Parse the user's filter

Extract from the user's prompt:
- **Industry / vertical** (optional — if absent, default to all ICP industries)
- **Region** (optional — default = all ICP-accepted regions)
- **Time window** (default = last 6 months)
- **Stage filter** (optional — pre-seed, seed, Series A, B, C, growth)
- **Funding amount range** (optional)
- **Exclude list** (optional — if user says "khác với batch trước", load previous CSV and exclude)

If filter is overly broad, still proceed (ICP filter narrows things). Only ask clarifying questions if the result is still ambiguous.

### Step 2 — Web-search across funding sources in parallel

Run searches in parallel across these sources:

- **Global**: Crunchbase, TechCrunch, PitchBook News, Tracxn, fintech.global
- **EU**: Sifted, Tech.eu, EU-Startups, Maddyness (FR), Deutsche Startups (DE), UKTN (UK)
- **ANZ**: StartupDaily, SmartCompany, Overnight Success
- **SEA**: e27, Tech in Asia, DealStreetAsia, Fintech News Singapore
- **JP**: TechCrunch Japan, Bridge, Forbes Japan Startup
- **KR**: Platum, Korea Economic Daily Startup
- **ME**: Wamda, Magnitt

Bias queries toward ICP verticals: `"SaaS" "Series A" funded 2026`, `"fintech" raised Series B 2026`, `"healthtech" funding 2026 SaaS`, etc.

For weekly roundups (UKTN, EU-Startups, SmartCompany), fetch full page and extract every ICP-fit company.

### Step 3 — Extract company records (apply ICP industry filter HERE)

For each funding result, BEFORE writing to record, classify against ICP:
- If clearly in ICP industries → extract record
- If clearly non-ICP (biotech/defense/space/quantum/HW energy/etc.) → DROP, do not record
- If borderline → default KEEP, flag in industry field

For each kept company, extract:

- `company` — official company name
- `website` — company website (root domain)
- `linkedin_company_url` — LinkedIn URL if visible in source; else construct from `linkedin.com/company/<slug>` pattern; leave blank if name ambiguous
- `country_hq` — country of headquarters
- `region` — one of: US, EU, UK, ANZ, APAC, JP, KR, ME, LATAM, AFRICA
- `sizing` — employee count range (`1-10`, `11-50`, `51-200`, `201-500`, `501-1000`, `1000+`). ONLY fill for ICP-fit companies AND only when the source explicitly mentions team size, headcount, or LinkedIn employee count is visible in search snippet. Leave blank otherwise. Do NOT invent.
- `industry` — classify using format `IT - SaaS [vertical]` when applicable, or the source's industry label
- `funding_round` — pre-seed / seed / Series A / B / C / growth / bridge / debt
- `funding_amount` — exact figure with currency (vd "$10M", "€7.5M", "£3M")
- `funding_date` — month + year (or specific date if known)
- `lead_investor` — primary investor; if co-led, list both
- `description` — 1-2 sentence summary of what the company does
- `use_of_funds` — short summary of what the company plans to do with the raised capital. Extract from source article. Leave blank if not specified.
- `source_url` — the URL where this funding was confirmed
- `Trigger` — LEAVE BLANK (user fills downstream during sales qualification)
- `Suggested` — LEAVE BLANK (user fills downstream)
- `Offers` — LEAVE BLANK (user fills downstream)
- `Ideal Prospect` — LEAVE BLANK (user fills downstream)

### Step 4 — Apply HQ blacklist filter

Drop companies with HQ in:
- India, Pakistan, Vietnam (competitor/origin geo)
- Russia, Belarus, Iran, North Korea (sanctioned/restricted geo)

### Step 5 — Apply exclusion list (if user provided)

If user said "khác với batch trước" or similar, load the previous CSV from outputs folder and drop any company name (case-insensitive) already present.

### Step 6 — Deduplicate and sort

- Deduplicate by company name (case-insensitive). If duplicates, keep most recent funding row.
- Sort by funding date (most recent first), then by funding amount descending.

### Step 7 — Save output CSV

Save to:

```
/Users/zoeynguyen/Downloads/Research AI Agent/funding_research_<YYYY-MM-DD>_<filter_summary>.csv
```

The CSV columns (in this order):

```
company,website,linkedin_company_url,country_hq,region,sizing,industry,funding_round,funding_amount,funding_date,lead_investor,description,use_of_funds,source_url,Trigger,Suggested,Offers,Ideal Prospect
```

Use UTF-8 encoding. The last 4 columns are always empty placeholders.

### Step 8 — Report to user

Report:
- Total companies found AFTER ICP filter
- Breakdown by region
- Breakdown by funding round
- Breakdown by ICP industry bucket
- How many non-ICP companies were dropped (with industries)
- How many dupes vs previous batch (if exclusion list applied)
- Earliest and most recent funding dates
- Path to saved CSV

## Important rules

- **Never invent funding figures.** If a number can't be confirmed in source, omit the company.
- **Never invent sizing.** Only fill `sizing` for ICP-fit companies when source explicitly mentions team/employee count. Default blank.
- **ICP industry filter is HARD.** Drop biotech/defense/space/quantum/HW immediately at extraction. Don't write them then delete — just skip.
- **Strict HQ blacklist.** Drop India/Pakistan/Vietnam/Russia/Belarus/Iran/NK HQ companies.
- **Empty placeholder columns stay empty.** Trigger, Suggested, Offers, Ideal Prospect are for user downstream — never auto-fill.
- **One CSV per run.**

## Common edge cases

- **Funded company is a biotech/defense/space**: SKIP. Even if amount is huge or stage is exciting.
- **AI hardware company (chips, quantum, photonics)**: SKIP.
- **AI software company on top of a hardware product**: KEEP if SW team is the substantive value (e.g. autonomous driving software stack).
- **"Climate tech" or "energy" company**: KEEP only if value prop is software (carbon accounting, energy SaaS, grid management SW). DROP if it's solar panels, electrolysers, batteries, fusion.
- **Borderline classification**: default KEEP, let user filter downstream.

## Scripts

This skill doesn't currently need helper scripts.
