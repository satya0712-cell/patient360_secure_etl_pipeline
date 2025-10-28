-- Build/refresh visit_fact (analytics)
DROP TABLE IF EXISTS analytics.visit_fact;
CREATE TABLE analytics.visit_fact AS
SELECT
  v.visit_id,
  v.appointment_id,
  v.patient_key,
  v.provider_id,
  v.visit_at,
  v.height_cm,
  v.weight_kg,
  v.systolic_bp,
  v.diastolic_bp,
  d.icd10
FROM staging.stg_visits v
LEFT JOIN staging.stg_diagnoses d
  ON v.visit_id = d.visit_id;

CREATE INDEX IF NOT EXISTS ix_visit_fact_visit_at ON analytics.visit_fact(visit_at);
CREATE INDEX IF NOT EXISTS ix_visit_fact_patient_key ON analytics.visit_fact(patient_key);