from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys, os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "etl"))

from extract import load_data
from transform import clean_airlines, clean_airports, clean_flights
from load import save_data


default_args = {
    "owner": "safia",
    "depends_on_past": False,
    "email": ["aithammouds@gmail.com"],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    "flight_etl_pipeline",
    default_args=default_args,
    description="Pipeline ETL pour retards et annulations de vols",
    schedule_interval="@daily", 
    start_date=datetime(2025, 9, 1),
    catchup=False,
    tags=["ETL", "flights"],
) as dag:

    
    def extract_task():
        global airlines, airports, flights
        airlines, airports, flights = load_data()

    extract_op = PythonOperator(
        task_id="extract",
        python_callable=extract_task,
    )

    
    def transform_task():
        global airlines_clean, airports_clean, flights_clean, cancellation_clean
        airlines_clean = clean_airlines(airlines)
        airports_clean = clean_airports(airports)
        flights_clean, cancellation_clean = clean_flights(flights)

    transform_op = PythonOperator(
        task_id="transform",
        python_callable=transform_task,
    )

    
    def load_task():
        save_data(airlines_clean, "airlines_clean")
        save_data(airports_clean, "airports_clean")
        save_data(flights_clean, "flights_clean")
        save_data(cancellation_clean, "cancellation_clean")

    load_op = PythonOperator(
        task_id="load",
        python_callable=load_task,
    )

    extract_op >> transform_op >> load_op
