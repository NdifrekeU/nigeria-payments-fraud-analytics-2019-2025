-- 01_schema_and_load.sql
-- Documents the normalized schema of payments_analytics.db (9 tables)
-- Tables are loaded via python/run_full_pipeline.py from data/processed/*.csv

SELECT name AS table_name,
       sql  AS create_statement
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;
