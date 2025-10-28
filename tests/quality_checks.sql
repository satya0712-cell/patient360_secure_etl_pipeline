-- Simple checks
-- 1) Row counts > 0 after load
SELECT 'stg_patients_count', COUNT(*) FROM staging.stg_patients;
SELECT 'stg_providers_count', COUNT(*) FROM staging.stg_providers;
SELECT 'stg_appointments_count', COUNT(*) FROM staging.stg_appointments;
SELECT 'stg_visits_count', COUNT(*) FROM staging.stg_visits;

-- 2) Null checks on keys
SELECT 'null_patient_keys_in_appointments', COUNT(*) FROM staging.stg_appointments WHERE patient_key IS NULL;
SELECT 'null_patient_keys_in_visits', COUNT(*) FROM staging.stg_visits WHERE patient_key IS NULL;

-- 3) Referentials
SELECT 'appointments_provider_fk_miss', COUNT(*) FROM staging.stg_appointments a
LEFT JOIN staging.stg_providers p ON a.provider_id = p.provider_id
WHERE p.provider_id IS NULL;