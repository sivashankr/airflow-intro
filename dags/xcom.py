from airflow.sdk import dag, task, Context

@dag()
def xcom_dag():

    @task
    def t1(**context: Context)-> None:
        val = 52
        context['ti'].xcom_push(key='my_key',value=val)

    @task
    def t2(**context: Context)-> None:
        val_new = context['ti'].xcom_pull(task_ids='t1', key='my_key')
        print(val_new)

    t1() >> t2()

xcom_dag()