-- 02_channel_mix_and_yoy.sql
-- Channel share evolution, HHI concentration, and YoY growth using CTEs & Window Functions

WITH fy AS (
    SELECT year_num,
           channel,
           channel_group,
           volume,
           value_ngn_tn,
           real_val_2020_tn,
           avg_ticket_ngn,
           vol_share_pct,
           val_share_pct
    FROM epayment_channels
    WHERE period_type = 'Full Year'
),
with_lag AS (
    SELECT *,
           LAG(volume) OVER (PARTITION BY channel ORDER BY year_num) AS prev_vol,
           LAG(value_ngn_tn) OVER (PARTITION BY channel ORDER BY year_num) AS prev_val_tn,
           LAG(real_val_2020_tn) OVER (PARTITION BY channel ORDER BY year_num) AS prev_real_tn
    FROM fy
)
SELECT year_num,
       channel,
       channel_group,
       ROUND(volume / 1e6, 2) AS vol_mn,
       ROUND(value_ngn_tn, 2) AS val_ngn_tn,
       ROUND(avg_ticket_ngn, 0) AS avg_ticket_ngn,
       ROUND(vol_share_pct, 2) AS vol_share_pct,
       ROUND(val_share_pct, 2) AS val_share_pct,
       ROUND((volume - prev_vol) * 100.0 / NULLIF(prev_vol, 0), 1) AS yoy_vol_pct,
       ROUND((value_ngn_tn - prev_val_tn) * 100.0 / NULLIF(prev_val_tn, 0), 1) AS yoy_nom_val_pct,
       ROUND((real_val_2020_tn - prev_real_tn) * 100.0 / NULLIF(prev_real_tn, 0), 1) AS yoy_real_val_pct
FROM with_lag
WHERE year_num IN (2020, 2023)
ORDER BY year_num, val_share_pct DESC;
