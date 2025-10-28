-- Build/refresh patient_dim (analytics)
DROP TABLE IF EXISTS analytics.patient_dim;
CREATE TABLE analytics.patient_dim AS
SELECT
  p.patient_key,
  MIN(p.created_at) AS first_seen_at,
  ANY_VALUE(p.gender) AS gender
FROM staging.stg_patients p
GROUP BY p.patient_key;

CREATE INDEX IF NOT EXISTS ix_patient_dim_key ON analytics.patient_dim(patient_key);