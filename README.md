# patient360_secure_etl_pipeline

**Purpose:** A senior-level, production-style demo showing a **PHI-aware healthcare data pipeline** that ingests synthetic patient & visit data, **masks/encrypts PHI**, loads into **Postgres**, and orchestrates with **Airflow**, with **audit logging**, **RBAC**, and **data catalog** examples.

> Designed to match Drive Health's Senior Data Engineer role: Postgres modeling, HIPAA mindset, PHI-aware ETL, auditability, access controls, data catalog, and Airflow orchestration.

---

## End-to-End Overview

1. **Generate Synthetic Healthcare Data** (patients, providers, appointments, visits, diagnoses) → `data/raw/*.csv`
2. **Mask & Encrypt PHI** (name, dob, ssn, phone, email) → `data/processed/*.csv`
3. **Load to Postgres** (staging + standardized models) → `sql/schema.sql`, `sql/models/*.sql`
4. **Governance & Security**
   - **Audit log** tables and patterns → `governance/audit/audit_logging.sql`
   - **RBAC and access partitioning** → `governance/policies/rbac.sql`
   - **Column-level protections** → `governance/policies/column_policies.sql`
   - **Data Catalog (YAML)** for discoverability → `governance/data_catalog.yaml`
5. **Airflow DAG** runs the pipeline with observability (start/end, SLA, retries) → `airflow/dags/drivehealth_phi_pipeline.py`
6. **Quality Checks** (row counts, null checks, referential integrity) → `tests/quality_checks.sql`

---

## Tech Choices (matching JD)

- **Postgres**: analytics-friendly schemas, indexing, query optimization
- **Airflow**: orchestration, retries, SLAs, lineage-friendly task boundaries
- **Python**: ETL steps and PHI masking/encryption
- **HIPAA mindset**: audit logs, least privilege RBAC, column protections
- **Data Catalog**: YAML-based metadata for datasets & fields

---

## Quick Start (Local Demo)

> You **do not need to run** this for the interview; this repo itself demonstrates senior-level design. If you want to run locally:

1. **Postgres**: start a local instance (Docker or managed). Create a DB `drivehealth_demo`.
2. **Apply Schema & Policies:**
   ```bash
   psql -d drivehealth_demo -f sql/schema.sql
   psql -d drivehealth_demo -f governance/audit/audit_logging.sql
   psql -d drivehealth_demo -f governance/policies/rbac.sql
   psql -d drivehealth_demo -f governance/policies/column_policies.sql
   ```
3. **Python env**:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r etl/requirements.txt
   ```
4. **Run ETL steps manually** (Airflow optional for local demo):
   ```bash
   python etl/generate_synthetic_data.py
   python etl/mask_phi.py
   python etl/load_to_postgres.py --host localhost --db drivehealth_demo --user app_loader --password <your_pw>
   ```
5. **Models & Checks**:
   ```bash
   psql -d drivehealth_demo -f sql/models/patient_dim.sql
   psql -d drivehealth_demo -f sql/models/visit_fact.sql
   psql -d drivehealth_demo -f tests/quality_checks.sql
   ```

---

## Folder Structure

```
patient360_secure_etl_pipeline/
├─ airflow/
│  └─ dags/drivehealth_phi_pipeline.py
├─ data/
│  ├─ raw/*.csv            # synthetic source data
│  └─ processed/*.csv      # masked/encrypted PHI
├─ etl/
│  ├─ generate_synthetic_data.py
│  ├─ mask_phi.py
│  ├─ load_to_postgres.py
│  ├─ config.yaml
│  └─ requirements.txt
├─ governance/
│  ├─ data_catalog.yaml
│  ├─ audit/audit_logging.sql
│  └─ policies/
│     ├─ rbac.sql
│     └─ column_policies.sql
├─ sql/
│  ├─ schema.sql
│  └─ models/
│     ├─ patient_dim.sql
│     └─ visit_fact.sql
├─ tests/quality_checks.sql
├─ notebooks/ (optional for EDA)
└─ README.md
```

---

## Talk Track (Interview)

- **PHI-Aware ETL**: Show masking/encryption step separating PHI from analytics identifiers; use of salted hashes for joinability without exposing raw PHI.
- **Auditability**: All loads write to `audit.event_log` with actor, action, object, checksum, and row counts.
- **RBAC**: Roles split into `phi_reader`, `analytics_reader`, `loader`, `governance_admin`. Column-level protections & views.
- **Postgres Modeling**: `patient_dim` and `visit_fact` with appropriate indexes for common queries; SCD-lite approach via effective/expired timestamps (extend via dbt in future).
- **Observability**: Airflow with retries, SLA miss email example, and task-level lineage (extract → mask → load → model → checks).
- **Data Catalog**: YAML with owners, tags (PHI, PII), retention, and data quality SLOs.

---

## Next Steps (Phase 2, optional)

- **dbt** models with tests and docs
- **Column-level encryption at rest** with KMS and client-side field-level encryption demo
- **Row-level security (RLS)** for tenant/department partitioning
- **Basic dashboard** (Metabase/Redash) over analytics schema
- **OpenLineage** or Marquez integration for lineage

---

© 2025 Satya Reddygari. MIT License recommended for public demo.