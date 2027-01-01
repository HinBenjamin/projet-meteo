from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


with DAG(dag_id="dag_meteo", schedule="@daily", start_date = datetime(2027, 1,1), catchup=False):
    extract = BashOperator(task_id="extract", cwd ="/opt/airflow/meteo", bash_command="/home/airflow/venv-meteo/bin/python extract.py")
    transform = BashOperator(task_id="transform", cwd ="/opt/airflow/meteo", bash_command="/home/airflow/venv-meteo/bin/python transform.py")
    load = BashOperator(task_id="load", cwd ="/opt/airflow/meteo", bash_command="/home/airflow/venv-meteo/bin/python load.py")
    requete = BashOperator(task_id="requete", cwd ="/opt/airflow/meteo", bash_command="/home/airflow/venv-meteo/bin/python requete.py")
    
    extract >>transform >>load >>requete 
    