import argparse, pandas as pd, psycopg2, yaml
from pathlib import Path

base = Path(__file__).resolve().parents[1]
proc_dir = base / "data" / "processed"

def load_table(conn, df, table):
    cols = ",".join(df.columns)
    vals = ",".join(["%s"] * len(df.columns))
    with conn.cursor() as cur:
        for row in df.itertuples(index=False, name=None):
            cur.execute(f"INSERT INTO {table} ({cols}) VALUES ({vals})", row)
    conn.commit()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--db", required=True)
    parser.add_argument("--user", required=True)
    parser.add_argument("--password", required=True)
    parser.add_argument("--port", default=5432, type=int)
    args = parser.parse_args()

    conn = psycopg2.connect(
        host=args.host, dbname=args.db, user=args.user, password=args.password, port=args.port
    )

    # Load staging
    tables = {
        "stg_patients": pd.read_csv(proc_dir / "patients_masked.csv"),
        "stg_providers": pd.read_csv(proc_dir / "providers.csv"),
        "stg_appointments": pd.read_csv(proc_dir / "appointments.csv"),
        "stg_visits": pd.read_csv(proc_dir / "visits.csv"),
        "stg_diagnoses": pd.read_csv(proc_dir / "diagnoses.csv"),
    }
    for t, df in tables.items():
        load_table(conn, df, t)

    # Audit example
    with conn.cursor() as cur:
        for t, df in tables.items():
            cur.execute(
                "INSERT INTO audit.event_log (actor, action, object, row_count) VALUES (%s,%s,%s,%s)",
                ("etl_app", "load", t, len(df)),
            )
    conn.commit()
    conn.close()
    print("Loaded all staging tables & wrote audit logs.")

if __name__ == "__main__":
    main()