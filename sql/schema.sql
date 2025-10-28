-- Core schemas
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS analytics;
CREATE SCHEMA IF NOT EXISTS audit;

-- Staging tables (masked PHI already applied before load)
CREATE TABLE IF NOT EXISTS staging.stg_patients (
  patient_key VARCHAR(32) PRIMARY KEY,
  gender CHAR(1),
  created_at TIMESTAMP,
  patient_id INT  -- kept only for demo reconciliation; restrict in production
);

CREATE TABLE IF NOT EXISTS staging.stg_providers (
  provider_id INT PRIMARY KEY,
  provider_name TEXT,
  specialty TEXT,
  npi TEXT
);

CREATE TABLE IF NOT EXISTS staging.stg_appointments (
  appointment_id INT PRIMARY KEY,
  patient_key VARCHAR(32),
  provider_id INT,
  scheduled_at TIMESTAMP,
  status TEXT
);

CREATE TABLE IF NOT EXISTS staging.stg_visits (
  visit_id INT PRIMARY KEY,
  appointment_id INT,
  patient_key VARCHAR(32),
  provider_id INT,
  visit_at TIMESTAMP,
  height_cm NUMERIC(5,1),
  weight_kg NUMERIC(5,1),
  systolic_bp INT,
  diastolic_bp INT
);

CREATE TABLE IF NOT EXISTS staging.stg_diagnoses (
  visit_id INT,
  icd10 TEXT,
  description TEXT
);

-- Audit
CREATE TABLE IF NOT EXISTS audit.event_log (
  id BIGSERIAL PRIMARY KEY,
  ts TIMESTAMP DEFAULT now(),
  actor TEXT,
  action TEXT,
  object TEXT,
  row_count INT,
  checksum TEXT
);

-- Analytics-friendly tables (built by models/*.sql)
-- See models files.