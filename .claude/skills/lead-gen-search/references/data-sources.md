# Funding research sources

Use parallel web search/fetch across regions. Bias queries toward ICP verticals and the user’s `$industry`.

## Global

Crunchbase (snippets), TechCrunch, PitchBook News, Tracxn, fintech.global

## EU

Sifted, Tech.eu, EU-Startups, Maddyness (FR), Deutsche Startups (DE), UKTN (UK)

## ANZ

StartupDaily, SmartCompany, Overnight Success

## SEA

e27, Tech in Asia, DealStreetAsia, Fintech News Singapore

## JP / KR / ME

TechCrunch Japan, Bridge, Forbes Japan Startup; Platum, Korea Economic Daily Startup; Wamda, Magnitt

## Query templates

Replace `{industry}`, `{company}`, `{year}`:

```
"{industry}" "Series A" OR "Seed" funded {year}
"{industry}" startup raised funding last 6 months
site:techcrunch.com "{company}" funding
"{company}" funding round press release
```

For weekly roundups (UKTN, EU-Startups, SmartCompany), fetch the full page and extract every ICP-fit company.

## Primary vs secondary

Prefer: company blog/press, SEC Form D (US), investor announcement.  
Secondary: TechCrunch, regional tech media.  
Aggregators: only when they link to a primary confirmation; column 13 should be the **best verifiable URL** you used.

## Region values (column 5)

Use one of: `US`, `EU`, `UK`, `ANZ`, `APAC`, `JP`, `KR`, `ME`, `LATAM`, `AFRICA`, or `North America` / `EMEA` when the user expects broader labels — stay consistent within a run.
