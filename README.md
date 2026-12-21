# Nigeria Digital Payments & E-Fraud Risk Landscape (2019–2025, w/ 2026 Updates)

[![Data: CBN | NIBSS | EFInA](https://img.shields.io/badge/Data-CBN%20%7C%20NIBSS%20%7C%20EFInA%20%7C%20AfricaNenda-0B1F3A)](docs/04_DATA_SOURCES.md)
[![Framework](https://img.shields.io/badge/Framework-Ask→Prepare→Process→Analyze→Share→Act-0F766E)](docs/01_PROJECT_CHARTER_ASK.md)
[![Stack](https://img.shields.io/badge/Stack-SQL%20%7C%20Python%20%7C%20Excel%20(444%20Formulas)%20%7C%20ReportLab-B45309)](#repository-structure)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An end-to-end **forensic data analytics portfolio project** (Project 2 of 2, companion to `nigeria-telecom-analytics-2015-2025`) examining **how Nigeria's digital payments boom separates from CPI inflation, Naira FX depreciation, single-incident fraud outliers, and media misreporting.**

---

## Executive Highlights

| Analytical Lens | Headline Narrative | Forensic / Adjusted Reality |
|---|---|---|
| **E-Payments (2020→2023)** | Nominal value surged **+79.9%** | CPI-deflated **real value grew +4.0%**; volume jumped **+281.8%**; ticket halved (**−52.9%**) |
| **NIP Instant Payments (2024)** | **₦1,078T** (+79.6% YoY in ₦) | **−3.2% YoY in USD** ($1,171B → $1,134B) due to FX depreciation |
| **Payment Fraud (2024→2025)** | Losses "fell **−50.5%**" (₦52.3B → ₦25.9B) | Stripping 2024's single **₦31.1B** outlier flips 2025 to **+22.2%** (**+16.1%** CBN basis); underlying trend **+₦3.31B/yr** |
| **Channel & Geo Risk** | Cases down **−45.5%** vs 2021 peak | Severity **5.8×** vs 2019; Mobile/Web/POS = **91.1%** of cases; Lagos = **63.4%** of 2025 fraud vol |
| **2025–2026 Rails Pulse** | Media cited "+220%" growth | *Apples-to-oranges error caught!* Verified Q1 2026 POS = **₦18.78T** (+79.0% YoY); MMOs **+81.3%**, PAPSS **+390.6%** |
| **Financial Inclusion (2026)** | Formal inclusion reached **73%** | Cleared 70% NFIS 3.0 target (**21%** excluded); **27pp rural gap**, **10% credit**, **9.1% pensions** remain |

---

## Key Visual Previews

![Nominal vs Real E-Payments](visualizations/01_epayment_explosion_nominal_vs_real.png)
![Fraud Outlier Decomposition](visualizations/05_fraud_outlier_decomposition_2019_2025.png)
![Channel Risk Matrix](visualizations/06_fraud_channel_risk_matrix_2023.png)

*(All 8 high-resolution charts are in [`visualizations/`](visualizations/).)*

---

## Repository Structure

```text
nigeria-payments-fraud-analytics-2019-2025/
├── README.md
├── LICENSE
├── requirements.txt
├── data/
│   ├── raw/                     # 10 verified source CSVs (CBN, NIBSS, EFInA, SIIPS, Macro)
│   └── processed/               # 8 cleaned analysis-ready CSVs + data dictionary
├── sql/
│   ├── 01_schema_and_load.sql
│   ├── 02_channel_mix_and_yoy.sql
│   ├── 03_fraud_severity_and_outlier.sql
│   ├── 04_real_vs_nominal_and_inclusion.sql
│   └── payments_analytics.db    # SQLite database (9 tables)
├── python/
│   └── run_full_pipeline.py     # Reconciliation proof, CPI/IQR/OLS audit & DB check
├── notebooks/
│   └── nigeria_payments_fraud_eda.ipynb
├── spreadsheets/
│   └── Nigeria_Payments_Fraud_Executive_Dashboard.xlsx   # 7 tabs, 444 live formulas, interactive dropdown!
├── visualizations/              # 8 publication-grade PNG charts
├── reports/
│   └── Nigeria_Payments_Fraud_Executive_Report.pdf       # 8-page ReportLab executive report
└── docs/
    ├── 01_PROJECT_CHARTER_ASK.md
    ├── 02_DATA_QUALITY_AUDIT_LOG.md
    ├── 03_EXECUTIVE_SUMMARY_REPORT.md
    └── 04_DATA_SOURCES.md
```

---

## Quickstart

```bash
git clone https://github.com/<your-username>/nigeria-payments-fraud-analytics-2019-2025.git
cd nigeria-payments-fraud-analytics-2019-2025
pip install -r requirements.txt
python python/run_full_pipeline.py
```

Open **`spreadsheets/Nigeria_Payments_Fraud_Executive_Dashboard.xlsx`** and toggle cell **`C4`** on the `Fraud_Outlier_Audit` tab to dynamically switch between *Headline*, *Excl. N31.1B (NIBSS)*, and *Excl. N30.0B (CBN)* across KPI cards, tables, and charts.

---

## Resume-Ready Bullet Points

- Audited 7 years of Nigerian e-payment & fraud data (CBN, NIBSS, EFInA, AfricaNenda) in **SQL, Python, and Excel**; proved exact 10-channel CBN reconciliation identity (`Sum − MMOs − Cheques = Published Total`, 0 txn residual) and flagged a widely reported **+220% press error**.
- Built an interactive **7-tab Excel dashboard (444 live formulas, scenario dropdown, native charts)** and **ReportLab executive PDF** showing nominal e-payments grew +79.9% vs. **+4.0% real CPI-adjusted** (2020→2023) and decomposing a **₦31.1B outlier** that flipped 2025 fraud from −50.5% to **+22.2%**.
- Quantified channel vulnerability (`χ²=147.59, p<0.001`: Web 3.40‰, Mobile 49.9% share) and EFInA A2F 2026 inclusion gaps (73% formal vs. 58% rural, 10% credit, 9.1% pensions) to prioritize ISO 20022 reporting, behavioral fraud controls, and rural fintech strategy.
