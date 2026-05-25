# ICP industries (single source of truth)

Apply at **extraction time** — drop non-ICP before building records. If the user passes `$industry`, narrow search queries but still enforce this list.

## In scope (KEEP)

1. **IT / SaaS** — any B2B SaaS sub-vertical
2. **Fintech** — banking, payments, lending, insurtech, regtech, wealthtech; crypto products with software focus
3. **Healthtech / Digital Health** — telehealth, EHR/EMR SaaS, clinical workflow, patient apps (not wet-lab biotech or drug discovery)
4. **E-commerce / Retail Tech** — marketplaces, D2C, retail SaaS, POS
5. **Edtech** — LMS, learning platforms, AI tutoring
6. **HR Tech / Future of Work** — recruiting, payroll, workforce ops, benefits
7. **Proptech / Real Estate Tech**
8. **Applied AI / ML Software** — agents, vertical AI, AI tooling, MLOps (not AI hardware/chips/wafer/quantum)
9. **Marketing Tech / Sales Tech / CRM**
10. **Logistics / Supply Chain Tech** — software and network platforms (not pure hardware fleet)
11. **Travel / Mobility Tech** — booking, fleet SaaS, micromobility software

## Out of scope (DROP)

- Pure biotech / pharma / drug discovery / lab research
- Defense / military hardware / weapons
- Space / satellites / launch / aerospace hardware
- Quantum / semiconductor / chip design / photonics manufacturing
- Pure deep-tech research (materials, fusion, etc.)
- Energy hardware (nuclear, hydrogen electrolysers, solar HW, battery HW)
- Climate/clean energy with hardware focus
- Robotics hardware (vs. robotics software/AI)
- Pure crypto/blockchain protocols (keep fintech-adjacent crypto SaaS)
- Gaming hardware / VR hardware
- Manufacturing hardware

## Edge cases

- Boundary (e.g. AI robotics): **KEEP** if clear software product team; **DROP** if value prop is purely physical/hardware.
- Climate tech SaaS (carbon accounting, ESG software) → **KEEP** under SaaS.
- Healthcare AI for clinical workflow → **KEEP**; protein folding / lab → **DROP**.
- Borderline when unsure → **KEEP**, note uncertainty in `Industry` field.

## Industry field format

Use `IT - SaaS [vertical]` when applicable, or the source’s label normalized to an ICP bucket above.
