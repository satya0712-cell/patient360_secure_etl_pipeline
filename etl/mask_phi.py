import pandas as pd, hashlib, yaml
from pathlib import Path

base = Path(__file__).resolve().parents[1]
raw_dir = base / "data" / "raw"
proc_dir = base / "data" / "processed"
proc_dir.mkdir(parents=True, exist_ok=True)

cfg = yaml.safe_load((base / "etl" / "config.yaml").read_text())
salt = cfg["security"]["salt"].encode()

def hashish(value: str) -> str:
    if pd.isna(value): 
        value = ""
    return hashlib.sha256(salt + str(value).encode()).hexdigest()[:16]

# Patients
patients = pd.read_csv(raw_dir / "patients.csv")
masked = patients.copy()
masked["patient_key"] = patients["patient_id"].apply(lambda x: hashish(f"patient:{x}"))
# Null-out or redact direct identifiers
for col in ["first_name","last_name","email","phone","address","ssn","dob"]:
    masked[col] = None
masked[["patient_key","gender","created_at","patient_id"]].to_csv(proc_dir / "patients_masked.csv", index=False)

# Providers (treat as non-PHI for this demo)
providers = pd.read_csv(raw_dir / "providers.csv")
providers.to_csv(proc_dir / "providers.csv", index=False)

# Appointments
appointments = pd.read_csv(raw_dir / "appointments.csv")
appointments["patient_key"] = appointments["patient_id"].apply(lambda x: hashish(f"patient:{x}"))
appointments[["appointment_id","patient_key","provider_id","scheduled_at","status"]].to_csv(proc_dir / "appointments.csv", index=False)

# Visits
visits = pd.read_csv(raw_dir / "visits.csv")
visits["patient_key"] = visits["patient_id"].apply(lambda x: hashish(f"patient:{x}"))
visits[["visit_id","appointment_id","patient_key","provider_id","visit_at","height_cm","weight_kg","systolic_bp","diastolic_bp"]]\
    .to_csv(proc_dir / "visits.csv", index=False)

# Diagnoses
diagnoses = pd.read_csv(raw_dir / "diagnoses.csv")
diagnoses.to_csv(proc_dir / "diagnoses.csv", index=False)

print("Masked/encrypted-like data written to", proc_dir)