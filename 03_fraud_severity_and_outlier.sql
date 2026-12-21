-- 03_fraud_severity_and_outlier.sql
-- Frequency x Severity fraud decomposition + single-incident outlier adjustment (2019-2025)

WITH base AS (
    SELECT year,
           reported_cases,
           actual_loss_ngn_bn,
           loss_excl_nibss_31_1b,
           attempted_fraud_ngn_bn,
           ROUND(avg_loss_per_case_ngn, 0) AS avg_loss_ngn,
           ROUND(real_avg_loss_2019_ngn, 0) AS real_avg_loss_2019_ngn,
           SUM(actual_loss_ngn_bn) OVER (ORDER BY year) AS cum_loss_bn
    FROM fraud_annual
)
SELECT year,
       reported_cases,
       ROUND(actual_loss_ngn_bn, 2) AS headline_loss_bn,
       ROUND(loss_excl_nibss_31_1b, 2) AS adj_loss_excl_31_1b_bn,
       ROUND(avg_loss_ngn, 0) AS avg_loss_per_case_ngn,
       real_avg_loss_2019_ngn,
       ROUND(actual_loss_ngn_bn * 100.0 / NULLIF(attempted_fraud_ngn_bn, 0), 1) AS conversion_loss_to_attempt_pct,
       ROUND(cum_loss_bn, 2) AS cumulative_loss_bn
FROM base
ORDER BY year;
