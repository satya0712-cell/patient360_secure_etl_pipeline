import pandas as pd, numpy as np
from pathlib import Path
from faker import Faker
import random

base = Path(__file__).resolve().parents[1]
raw_dir = base / "data" / "raw"
raw_dir.mkdir(parents=True, exist_ok=True)

fake = Faker()

# Generate patients
patients = []
for pid in range(1, 501):
    dob = fake.date_of_birth(minimum_age=0, maximum_age=95)
    patients.append({
        "patient_id": pid,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "dob": dob.isoformat(),
        "ssn": fake.ssn(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "address": fake.address().replace("\n", ", "),
        "gender": random.choice(["F","M","O"]),
        "created_at": fake.date_time_between(start_date="-180d", end_date="now").isoformat(),
    })
pd.DataFrame(patients).to_csv(raw_dir / "patients.csv", index=False)

# Providers
providers = []
specialties = ["Primary Care","Cardiology","Endocrinology","Neurology","Oncology","Dermatology"]
for did in range(1, 51):
    providers.append({
        "provider_id": did,
        "provider_name": fake.name(),
        "specialty": random.choice(specialties),
        "npi": fake.bothify(text="##########"),
    })
pd.DataFrame(providers).to_csv(raw_dir / "providers.csv", index=False)

# Appointments / Visits
appointments = []
visits = []
diagnoses = []
icd10 = ["E11.9","I10","J06.9","M54.5","E78.5","R51.9","K21.9","N39.0"]

aid = 1
vid = 1
for _ in range(1000):
    p = random.randint(1, 500)
    d = random.randint(1, 50)
    appt_date = fake.date_time_between(start_date="-120d", end_date="+5d")
    status = random.choice(["scheduled","completed","no_show","cancelled"])
    appointments.append({
        "appointment_id": aid,
        "patient_id": p,
        "provider_id": d,
        "scheduled_at": appt_date.isoformat(),
        "status": status,
    })
    if status == "completed":
        visit_time = fake.date_time_between(start_date=appt_date, end_date="now")
        visits.append({
            "visit_id": vid,
            "appointment_id": aid,
            "patient_id": p,
            "provider_id": d,
            "visit_at": visit_time.isoformat(),
            "height_cm": round(random.uniform(140, 200),1),
            "weight_kg": round(random.uniform(45, 130),1),
            "systolic_bp": random.randint(95, 160),
            "diastolic_bp": random.randint(60, 100),
        })
        # 1-3 diagnoses
        for _ in range(random.randint(1,3)):
            diagnoses.append({
                "visit_id": vid,
                "icd10": random.choice(icd10),
                "description": "Synthetic diagnosis",
            })
        vid += 1
    aid += 1

pd.DataFrame(appointments).to_csv(raw_dir / "appointments.csv", index=False)
pd.DataFrame(visits).to_csv(raw_dir / "visits.csv", index=False)
pd.DataFrame(diagnoses).to_csv(raw_dir / "diagnoses.csv", index=False)

print("Synthetic data written to", raw_dir)