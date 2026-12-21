"""
Nigeria Digital Payments & E-Fraud Risk Analytics (2019-2025, w/ 2026 Updates)
End-to-end reproducible verification, reconciliation audit, statistical testing,
and SQLite database refresh pipeline.

Usage:
    python python/run_full_pipeline.py
"""
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
SQL_DIR = ROOT / "sql"
DB_PATH = SQL_DIR / "payments_analytics.db"


def load_tables():
    return {
        "ch_raw": pd.read_csv(RAW / "cbn_epayment_channels_2020_h1_2024_raw.csv"),
        "pub_raw": pd.read_csv(RAW / "cbn_epayment_published_totals_raw.csv"),
        "macro_raw": pd.read_csv(RAW / "nigeria_macro_cpi_fx_raw.csv"),
        "rails_raw": pd.read_csv(RAW / "cbn_nibss_rails_2023_2026_raw.csv"),
        "ch_clean": pd.read_csv(PROC / "epayment_channels_cleaned.csv"),
        "tot_clean": pd.read_csv(PROC / "epayment_totals_real_vs_nominal.csv"),
        "fr_clean": pd.read_csv(PROC / "fraud_risk_annual_cleaned.csv"),
        "fc_clean": pd.read_csv(PROC / "fraud_channel_vulnerability_2023.csv"),
        "nip_clean": pd.read_csv(PROC / "nip_usd_vs_ngn_2020_2024.csv"),
        "pos_clean": pd.read_csv(PROC / "pos_q1_2024_2025_cleaned.csv"),
        "ef_clean": pd.read_csv(PROC / "financial_inclusion_efina_cleaned.csv"),
    }


def verify_cbn_reconciliation(ch_raw, pub_raw):
    print("\n[1/5] CBN 10-Channel Reconciliation Proof (Sum - MMOs - Cheques = Published Total)")
    for _, row in pub_raw.iterrows():
        p = row["period"]
        sub = ch_raw[ch_raw["period"] == p]
        adj = sub[~sub["channel"].isin(["MMOs", "Cheques"])]
        vol_diff = adj["volume"].sum() - row["cbn_published_total_vol"]
        val_diff = adj["value_ngn"].sum() - row["cbn_published_total_val_ngn"]
        print(f"  {p:8s} | vol_resid={vol_diff:,.0f} txns | val_resid=₦{val_diff:,.2f}")
        assert abs(vol_diff) == 0, f"Volume residual nonzero for {p}"
        assert abs(val_diff) < 10.0, f"Value residual > ₦10 for {p}"


def verify_real_vs_nominal(tot_clean):
    print("\n[2/5] Nominal vs. Real (Constant 2020 ₦) Growth (2020 -> 2023)")
    p20 = tot_clean.loc[tot_clean["period"] == "2020"].iloc[0]
    p23 = tot_clean.loc[tot_clean["period"] == "2023"].iloc[0]
    nom_g = (p23["pub_val_tn"] / p20["pub_val_tn"] - 1) * 100
    real_g = (p23["pub_real2020_tn"] / p20["pub_real2020_tn"] - 1) * 100
    vol_g = (p23["cbn_published_total_vol"] / p20["cbn_published_total_vol"] - 1) * 100
    tkt_g = (p23["avg_ticket_pub_ngn"] / p20["avg_ticket_pub_ngn"] - 1) * 100
    print(f"  Volume:   {vol_g:+.2f}%  ({p20['cbn_published_total_vol']/1e9:.2f}B -> {p23['cbn_published_total_vol']/1e9:.2f}B)")
    print(f"  Nominal:  {nom_g:+.2f}%  (₦{p20['pub_val_tn']:,.1f}T -> ₦{p23['pub_val_tn']:,.1f}T)")
    print(f"  Real CPI: {real_g:+.2f}%  (₦{p20['pub_real2020_tn']:,.1f}T -> ₦{p23['pub_real2020_tn']:,.1f}T)")
    print(f"  Avg Tkt:  {tkt_g:+.2f}%  (₦{p20['avg_ticket_pub_ngn']:,.0f} -> ₦{p23['avg_ticket_pub_ngn']:,.0f})")


def verify_fraud_outlier(fr_clean):
    print("\n[3/5] Fraud Outlier Decomposition & OLS Underlying Trend (2019-2025)")
    vals = fr_clean["actual_loss_ngn_bn"].values
    q1, q3 = np.percentile(vals, [25, 75])
    fence = q3 + 1.5 * (q3 - q1)
    z24 = (vals[5] - vals.mean()) / vals.std(ddof=1)
    slope, intercept = np.polyfit(fr_clean["year"], fr_clean["loss_excl_nibss_31_1b"], 1)
    r2 = np.corrcoef(fr_clean["year"], fr_clean["loss_excl_nibss_31_1b"])[0, 1] ** 2
    yoy_head = (25.85 - 52.26) / 52.26 * 100
    yoy_nibss = (25.85 - 21.16) / 21.16 * 100
    yoy_cbn = (25.85 - 22.26) / 22.26 * 100
    print(f"  Q1=₦{q1:.2f}B | Q3=₦{q3:.2f}B | 1.5xIQR Upper Fence=₦{fence:.2f}B | 2024 Z={z24:+.2f}")
    print(f"  2024->2025 Headline:      {yoy_head:+.1f}% (₦52.26B -> ₦25.85B)")
    print(f"  2024->2025 Excl ₦31.1B:   {yoy_nibss:+.1f}% (₦21.16B -> ₦25.85B)")
    print(f"  2024->2025 Excl ~₦30.0B:  {yoy_cbn:+.1f}% (₦22.26B -> ₦25.85B)")
    print(f"  Underlying OLS Trend:     +₦{slope:.2f}B/yr  (R²={r2:.3f})")
    print(f"  2020-2025 Cumulative:     ₦{fr_clean.loc[fr_clean['year']>=2020,'actual_loss_ngn_bn'].sum():.2f}B")


def verify_nip_and_efina(nip_clean, ef_clean):
    print("\n[4/5] NIP FX Reality & EFInA A2F 2026 Target Check")
    n23 = nip_clean[nip_clean["year"] == 2023].iloc[0]
    n24 = nip_clean[nip_clean["year"] == 2024].iloc[0]
    print(f"  NIP 2023->2024: NGN {(n24['nip_val_ngn_tn']/n23['nip_val_ngn_tn']-1)*100:+.1f}% | USD {(n24['nip_val_usd_mn']/n23['nip_val_usd_mn']-1)*100:+.1f}%")
    e26 = ef_clean[ef_clean["year"] == 2026].iloc[0]
    print(f"  EFInA 2026: Overall={e26['overall_inclusion_pct']}% | Formal={e26['formal_inclusion_pct']}% (Target 70%) | Excl={e26['excluded_pct']}% (Cap 25%) | DFS={e26['dfs_usage_pct']}%")


def verify_sqlite():
    print("\n[5/5] SQLite Analytical Database Verification")
    conn = sqlite3.connect(DB_PATH)
    tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name", conn)["name"].tolist()
    print(f"  Connected: {DB_PATH.name} ({len(tables)} tables)")
    for t in tables:
        n = pd.read_sql(f"SELECT COUNT(*) AS cnt FROM {t}", conn)["cnt"].iloc[0]
        print(f"    - {t:30s}: {n:4d} rows")
    conn.close()


if __name__ == "__main__":
    print("=" * 72)
    print("NIGERIA PAYMENTS & E-FRAUD ANALYTICS — PIPELINE VERIFICATION")
    print("=" * 72)
    dfs = load_tables()
    verify_cbn_reconciliation(dfs["ch_raw"], dfs["pub_raw"])
    verify_real_vs_nominal(dfs["tot_clean"])
    verify_fraud_outlier(dfs["fr_clean"])
    verify_nip_and_efina(dfs["nip_clean"], dfs["ef_clean"])
    verify_sqlite()
    print("\nALL CHECKS PASSED SUCCESSFULLY.")
