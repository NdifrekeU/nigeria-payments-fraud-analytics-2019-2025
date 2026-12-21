-- 04_real_vs_nominal_and_inclusion.sql
-- NIP FX-adjusted divergence (NGN vs USD) + EFInA A2F vs NFIS 3.0 targets

-- Part A: NIP Volume vs NGN vs USD
SELECT year,
       nip_vol_bn,
       ROUND(nip_val_ngn_tn, 2) AS nip_val_ngn_tn,
       ROUND(nip_val_usd_mn / 1000.0, 2) AS nip_val_usd_bn,
       ROUND(implied_ngn_per_usd, 1) AS implied_ngn_per_usd,
       ROUND(vol_yoy_pct, 1) AS vol_yoy_pct,
       ROUND(ngn_yoy_pct, 1) AS ngn_yoy_pct,
       ROUND(usd_yoy_pct, 1) AS usd_yoy_pct
FROM nip_usd_ngn
ORDER BY year;

-- Part B: EFInA Financial Inclusion vs NFIS 3.0 Benchmarks
SELECT year,
       edition,
       formal_inclusion_pct,
       excluded_pct,
       dfs_usage_pct,
       ROUND(vs_formal_target_pp, 1) AS vs_70pct_formal_target_pp,
       ROUND(vs_excl_target_pp, 1) AS vs_25pct_excl_target_pp,
       CASE WHEN meets_nfis3 = 1 THEN 'PASS' ELSE 'GAP' END AS nfis3_status
FROM efina_inclusion
ORDER BY year, edition;
