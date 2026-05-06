from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

from fetch_users import fetch_all_users
from fetch_products import fetch_all_products
from fetch_carts import fetch_all_carts
from load_to_postgres import connect_to_db, load_users, load_products, load_carts

# ── Task functions ──────────────────────────────────────────

def task_fetch_and_load_users():
    conn = connect_to_db()
    try:
        data = fetch_all_users()
        if data:
            load_users(conn, data)
    finally:
        conn.close()

def task_fetch_and_load_products():
    conn = connect_to_db()
    try:
        data = fetch_all_products()
        if data:
            load_products(conn, data)
    finally:
        conn.close()

def task_fetch_and_load_carts():
    conn = connect_to_db()
    try:
        data = fetch_all_carts()
        if data:
            load_carts(conn, data)
    finally:
        conn.close()

# ── DAG definition ──────────────────────────────────────────

with DAG(
    dag_id="ecommerce_ingest_pipeline",
    description="Fetch users, products, and carts from DummyJSON and load to PostgreSQL",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["ecommerce", "ingestion"],
) as dag:

    fetch_users = PythonOperator(
        task_id="fetch_and_load_users",
        python_callable=task_fetch_and_load_users,
    )

    fetch_products = PythonOperator(
        task_id="fetch_and_load_products",
        python_callable=task_fetch_and_load_products,
    )

    fetch_carts = PythonOperator(
        task_id="fetch_and_load_carts",
        python_callable=task_fetch_and_load_carts,
    )

    # Users and products run in parallel, carts run after both finish
    [fetch_users, fetch_products] >> fetch_carts