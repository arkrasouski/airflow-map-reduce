import datetime as dt


from airflow.sdk import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
#from airflow.operators.bash import BashOperator
from airflow.providers.ssh.operators.ssh import SSHOperator

DEFAULT_ARGS={
    "depends_on_past": False,
    "email": ["arkrasouski@arortem.ru"],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": dt.timedelta(minutes=5),
    # 'queue': 'bash_queue',
    # 'pool': 'backfill',
    # 'priority_weight': 10,
    # 'end_date': datetime(2016, 1, 1),
    # 'wait_for_downstream': False,
    # 'sla': timedelta(hours=2),
    # 'execution_timeout': timedelta(seconds=300),
    # 'on_failure_callback': some_function,
    # 'on_success_callback': some_other_function,
    # 'on_retry_callback': another_function,
    # 'sla_miss_callback': yet_another_function,
    # 'trigger_rule': 'all_success'


}


with DAG(
    dag_id="mapreduce-dag",
    start_date=dt.datetime(2025, 9, 7),
    default_args=DEFAULT_ARGS,
    schedule="@daily",
) as dag:
    EmptyOperator(task_id="task")

# start_mapreduce = BashOperator(
#     task_id='start_mapreduce',
#     bash_command="""
#                     ssh -o StrictHostKeyChecking=no -i /root/.ssh/id_rsa arkrasovski@172.17.0.1 \
#                     "bash /home/arkrasovski/movies/run.sh {{ ds }}"
#                 """,
#     dag=dag,
# )
run_task = SSHOperator(
    task_id='run_local_run_sh',
    ssh_conn_id='ssh_hadoop',  # ID подключения, которое создали
    command='bash /home/arkrasouski/airflow-map-reduce/run.sh {{ ds }}',
    dag=dag
)
run_task