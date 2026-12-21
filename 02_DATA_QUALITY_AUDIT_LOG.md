# 02 — Six-Point Forensic Data Quality Audit Log

Every discrepancy encountered across CBN, NIBSS, EFInA, AfricaNenda, and media sources was audited, verified programmatically, and documented before visualization or modeling.

| ID | Issue / Anomaly | Severity | Affected Source | Verification / Root Cause | Mitigation Applied |
|---|---|---|---|---|---|
| **DQ-01** | CBN Published Total ≠ Sum(10 Channels) | HIGH | CBN e-Payment Portal | Proved exact Python identity: `Sum(10) − MMOs − Cheques = Published Total` (**0 txn residual**, ≤₦4.75 rounding). | Retained both series; added live `SUMIFS` proof in Excel `Channel_Mix` tab. |
| **DQ-02** | 2024 Single-Incident Fraud Outlier | HIGH | NIBSS / CBN PSV 2028 | ₦52.26B headline (**Z = +2.05**, exceeds **₦36.12B** 1.5×IQR fence) driven by a single entity (₦31.1B NIBSS / ~₦30B CBN). | Interactive scenario toggle in Excel; dual-trend chart showing underlying **+22.2%** / **+16.1%** growth. |
| **DQ-03** | Press "+220% E-Payment Surge" Error | HIGH | July 2026 News Coverage | Compared CBN 2025 **all-channel** total (₦3.458Q) against NIBSS 2024 **NIP-only** total (₦1.078Q). | Excluded from YoY charts; explicitly flagged in report and README. |
| **DQ-04** | Institutional Under-Reporting Bias | MED | NIBSS 2023 & 2025 | Only 60 of 163 institutions reported in 2023; Q4 2025 fraud reporting fell **34%**, with some reporting zero. | Coverage caveats printed directly in fraud chart footers and report callouts. |
| **DQ-05** | Schema Breaks & Restatements | MED | CBN / EFInA / NIBSS | CBN shifted 12 → 10 channel buckets post-2019; EFInA restated 2020 (51% → 56% formal); Q1 2025 POS cited as ₦10.49T (FDC) vs ₦10.52T (Pryme); NPS rolling out alongside NIP. | Kept legacy/restated rows explicitly labeled; never silently spliced incompatible series. |
| **DQ-06** | Secondary Misattribution & FX Gap | MED | Techpoint / SIIPS 2025 | Secondary summary pinned ₦11.61B fraud to 2022 (actually 2020); SIIPS implied FX differs from CBN official annual average. | Prioritized primary NIBSS/CBN reports; computed and displayed implied FX column. |
