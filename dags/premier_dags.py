from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(dag_id= "premier_dag", schedule = None) : 
    debut = BashOperator(task_id="debut", bash_command = "echo bonjour")
    meanwhile = BashOperator(task_id="en_cours", bash_command = "echo en cours")
    fin = BashOperator(task_id="fin", bash_command = "echo fini")
    
    debut >> meanwhile >> fin