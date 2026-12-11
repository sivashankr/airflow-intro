from airflow.sdk import dag, task, Context

@dag()
def xcom_new_dag():

    @task
    def t1() -> int:
        val = 52
        return val

    @task
    def t2(val: int):
        print(val)

    val= t1()
    t2(val)

xcom_new_dag()