import os
from fetch_users import fetch_all_users
from fetch_products import fetch_all_products
from fetch_carts import fetch_all_carts
from load_to_postgres import connect_to_db, load_users, load_products, load_carts

if __name__ == "__main__":
    print("🚀 Starting full data ingestion...")

    users = fetch_all_users()
    products = fetch_all_products()
    carts = fetch_all_carts()

    conn = connect_to_db()

    load_users(conn, users)
    load_products(conn, products)
    load_carts(conn, carts)

    conn.close()
    print("✅ All data loaded successfully!")