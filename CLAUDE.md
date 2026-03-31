# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project does

A local data pipeline that loads campus food delivery order data from a CSV into a PostgreSQL database running in Docker. The pipeline is intentionally simple: one CSV, one Python script, one Docker service.

## Commands

**Start the database:**
```bash
docker compose up -d
```

**Load data into the database:**
```bash
python load_data.py
```

**Connect to the database via terminal:**
```bash
docker exec -it campus_bites_db psql -U postgres -d campus_bites
```

**Stop the database (keeps data):**
```bash
docker compose down
```

**Stop and wipe all data:**
```bash
docker compose down -v
```

## Architecture

```
data/campus_bites_orders.csv  →  load_data.py  →  Postgres (Docker)
```

- **`docker-compose.yml`** — runs a single Postgres 15 container named `campus_bites_db`, persists data in a named volume `pgdata`
- **`load_data.py`** — connects to Postgres, creates the `orders` table if it doesn't exist, reads the CSV with pandas, converts `promo_code_used` and `is_reorder` from Yes/No strings to booleans, then inserts all rows using `ON CONFLICT DO NOTHING` to avoid duplicates
- **`data/campus_bites_orders.csv`** — source data with columns: `order_id`, `order_date`, `order_time`, `customer_segment`, `order_value`, `cuisine_type`, `delivery_time_mins`, `promo_code_used`, `is_reorder`

## Database connection details

| Setting  | Value         |
|----------|---------------|
| Host     | localhost     |
| Port     | 5432          |
| Database | campus_bites  |
| Username | postgres      |
| Password | postgres      |

## Dependencies

`load_data.py` requires `pandas` and `psycopg2`. Install into the venv:
```bash
pip install pandas psycopg2-binary
```
