# pyright: reportCallIssue=false
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG
...

DAY = "{{ macros.ds_add(ds, -1) }}"  # previous day
PROJECT = "/opt/airflow/project"

with DAG(dag_id="weather_pipeline", schedule="@daily", catchup=False):
    ingest = BashOperator(
        task_id="ingest", cwd=PROJECT, retries=2,
        bash_command=f"python src/ingest.py {DAY}",
    )
    load = BashOperator(
        task_id="load", cwd=PROJECT,
        bash_command=f"python src/load.py {DAY}",
    )
    check = BashOperator(
        task_id="check", cwd=PROJECT,
        bash_command=f"python src/check.py {DAY}",
    )

    ingest.set_downstream(load)
    load.set_downstream(check)
