# Campus Bites Pipeline

A local PostgreSQL database for analyzing campus food delivery orders.

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running

## Setup

1. Clone the repository
2. From the project root, run:

```bash
docker compose up -d
```

That's it. The database starts, the table is created, and the CSV data is loaded automatically.

## Connecting to the Database

**From the terminal:**

```bash
docker exec -it campus_bites_db psql -U postgres -d campus_bites
```

**Connection details (for GUI tools like DBeaver or TablePlus):**

| Setting  | Value      |
|----------|------------|
| Host     | localhost  |
| Port     | 5432       |
| Database | campus_bites |
| Username | postgres   |
| Password | postgres   |

## Running Queries

Once connected via psql, run any SQL query:

```sql
SELECT * FROM orders LIMIT 10;
SELECT cuisine_type, COUNT(*) FROM orders GROUP BY cuisine_type;
```

## Stopping the Database

```bash
docker compose down
```

To stop and delete all data (full reset):

```bash
docker compose down -v
```
