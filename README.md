# Retail Sales ETL (Docker + Postgres)

A small, production-style ETL pipeline that ingests retail sales data from a CSV file, applies transformations, writes staging/processed outputs, and loads the final data into a Postgres database — all containerized with Docker Compose.

## What this project does

**Pipeline flow:**

`data/raw/sales.csv` → **Extract** → **Transform** → `data/staging/sales_stage.csv` → **Load** → `data/processed/sales_loaded.csv` → **Postgres table: `sales`**

### Key features
- Modular ETL code: `extract.py`, `transform.py`, `load.py`, orchestrated by `main.py`
- Dockerized execution (consistent runs across machines)
- Postgres database container + persistent volume
- Structured logging to `logs/etl.log`
- Clear data layering: **raw → staging → processed**

## Project structure

retail_sales_etl_postgres/
├── README.md
├── data/
│ ├── raw/
│ │ └── sales.csv
│ ├── staging/
│ │ └── sales_stage.csv
│ └── processed/
│ └── sales_loaded.csv
├── logs/
│ └── etl.log
├── src/
│ ├── init.py
│ ├── extract.py
│ ├── transform.py
│ ├── load.py
│ ├── logger.py
│ └── main.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── .env
---
## Features

- Modular ETL design (extract / transform / load)
- Dockerized execution for consistency and reusability
- Postgres database with persistent volume
- Structured logging to file and console
- Clear data layering: raw → staging → processed
- Re-runnable batch ETL job
---

## Prerequisites

- Docker Desktop
- Git

---
## Setup

### 1. Create `.env` file

Create a `.env` file in the project root:

```env
POSTGRES_USER=retail_user
POSTGRES_PASSWORD=retail_pass
POSTGRES_DB=retail_db
POSTGRES_HOST=postgres
POSTGRES_PORT=5432


## How to Run the Pipeline

# 1. Open a terminal
Use a terminal (VS Code terminal or system terminal) and navigate to the project root directory where `docker-compose.yml` is located.

```bash
cd retail_sales_etl_postgres

# Start Postgres

```bash
docker compose up -d postgres

# Run the ETL pipeline

docker compose run --rm etl

## Verification
# 1. Check Generated Files

ls data/staging
ls data/processed

Expected files:
data/staging/sales_stage.csv
data/processed/sales_loaded.csv

# 2. Check ETL Logs

cat logs/etl.log

You should see:
ETL pipeline started
Extracted rows
Transformation complete
Load completed successfully

# 3. Verify Data in Postgres

docker exec -it retail_postgres psql -U retail_user -d retail_db
SELECT * FROM sales;

You should see transformed data including the total_amount column.

## Re-run Instructions

To safely re-run the ETL pipeline:

docker compose run --rm etl

This reprocesses the data and replaces the sales table.

## Stop and Reset

# Stop all containers:

docker compose down

# Full reset (including database data):

docker compose down -v

This removes the Postgres volume and all stored data.

## Architecture Overview

1.Extract reads immutable raw data
2.Transform applies business logic and writes staging output
3.Load persists data to Postgres and processed files
4.Docker ensures consistent execution across environments
5.Volumes persist database and output files
6.Logs provide full observability

##Learning Outcomes

1.Designing modular ETL pipelines
2.Understanding data layering (raw → staging → processed)
3.Using Docker Compose for multi-service orchestration
4.Persisting data with Docker volumes
5.Implementing structured logging
6.Building re-runnable, production-ready data workflows