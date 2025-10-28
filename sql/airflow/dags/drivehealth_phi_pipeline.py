from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "data_platform",
    "depends_on_past": False,
    "email": ["alerts@drivehealth.demo"],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="drivehealth_phi_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    sla_miss_callback=None,
    description="PHI-aware ETL → Mask → Load to Postgres → Models → Quality checks",
) as dag:

    t_generate = BashOperator(
        task_id="generate_synthetic_data",
        bash_command="python /usr/local/airflow/dags/../etl/generate_synthetic_data.py",
    )

    t_mask = BashOperator(
        task_id="mask_phi",
        bash_command="python /usr/local/airflow/dags/../etl/mask_phi.py",
    )

    t_load = BashOperator(
        task_id="load_to_postgres",
        bash_command=(
            "python /usr/local/airflow/dags/../etl/load_to_postgres.py "
            "--host $PGHOST --db $PGDATABASE --user $PGUSER --password $PGPASSWORD"
        ),
    )

    t_models_dim = BashOperator(
        task_id="build_patient_dim",
        bash_command="psql -h $PGHOST -d $PGDATABASE -U $PGUSER -c \"\\i /usr/local/airflow/dags/../sql/models/patient_dim.sql\"",
    )

    t_models_fact = BashOperator(
        task_id="build_visit_fact",
        bash_command="psql -h $PGHOST -d $PGDATABASE -U $PGUSER -c \"\\i /usr/local/airflow/dags/../sql/models/visit_fact.sql\"",
    )

    t_quality = BashOperator(
        task_id="run_quality_checks",
        bash_command="psql -h $PGHOST -d $PGDATABASE -U $PGUSER -c \"\\i /usr/local/airflow/dags/../tests/quality_checks.sql\"",
    )

    t_generate >> t_mask >> t_load >> [t_models_dim, t_models_fact] >> t_quality