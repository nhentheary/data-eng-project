# Data Engineering Docker Project

A data pipeline that fetches e-commerce data (users, products, carts) from the DummyJSON API and loads it into PostgreSQL — all running inside Docker.

---

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop) — make sure it's **open and running**
- [pgAdmin 4](https://www.pgadmin.org/download/) — to view the data after the pipeline runs

---

## Starting the Project

Open a terminal in the project folder and run:

```bash
docker-compose up -d
```

That's it. Docker will pull all the images and start every service automatically. Wait about **1–2 minutes** for everything to become healthy.

To check that all services are running:

```bash
docker-compose ps
```

Wait until `airflow-apiserver` shows **healthy** before opening the UI.

---

## Running the Pipeline

1. Open **http://localhost:8080** in your browser
2. Log in with `airflow` / `airflow`
3. Find the DAG named **`ecommerce_ingest_pipeline`**
4. Click the **▶** button to trigger it

---

## Viewing the Data in pgAdmin

Open **pgAdmin**, then register a new server with these details:

**Right-click Servers → Register → Server...**

| Tab | Field | Value |
|---|---|---|
| General | Name | `Ecommerce Project` (or anything you like) |
| Connection | Host | `localhost` |
| Connection | Port | `5434` |
| Connection | Database | `ecommerce_db` |
| Connection | Username | `admin` |
| Connection | Password | `admin123` |

Once connected, navigate to:

```
Servers → Ecommerce Project → Databases → ecommerce_db → Schemas → raw → Tables
```

Right-click any table (e.g. `users`, `products`, `carts`) → **View/Edit Data → First 100 Rows**

---

## Stopping the Project

```bash
# Stop all services (keeps your data)
docker-compose down

# Stop and wipe all data (full reset)
docker-compose down -v
```

---

## Useful Commands

```bash
# View logs for a service
docker-compose logs -f airflow-scheduler
docker-compose logs -f airflow-worker
docker-compose logs -f postgres

# Restart a single service
docker-compose restart airflow-scheduler
```
