-- Column-level protections demo (conceptual).
-- In a real system you'd implement:
--  - views that exclude PHI columns
--  - RLS policies for tenant/department partitioning
--  - column masking via native features or UDFs

-- Example: create a safe view for analytics that hides direct identifiers
CREATE OR REPLACE VIEW analytics.v_patient_safe AS
SELECT patient_key, gender, first_seen_at
FROM analytics.patient_dim;