import pandas as pd
import psycopg2

# Connect to the PostgreSQL database running in Docker
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="campus_bites",
    user="postgres",
    password="postgres"
)
cursor = conn.cursor()

# Create the orders table if it doesn't already exist, with the correct column names and data types
cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id           INTEGER PRIMARY KEY,
        order_date         DATE,
        order_time         TIME,
        customer_segment   VARCHAR(50),
        order_value        NUMERIC(10, 2),
        cuisine_type       VARCHAR(50),
        delivery_time_mins INTEGER,
        promo_code_used    BOOLEAN,
        is_reorder         BOOLEAN
    );
""")

# Read the CSV file into a pandas DataFrame (like a table in memory)
df = pd.read_csv("data/campus_bites_orders.csv")

# Convert Yes/No text values to True/False booleans, which is what PostgreSQL expects
# fillna(False) handles any rows where the value is missing
df["promo_code_used"] = df["promo_code_used"].map({"Yes": True, "No": False}).fillna(False)
df["is_reorder"] = df["is_reorder"].map({"Yes": True, "No": False}).fillna(False)

# Loop through every row in the DataFrame and insert it into the database.
# ON CONFLICT DO NOTHING means if a row with the same order_id already exists, skip it.
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO orders (
            order_id, order_date, order_time, customer_segment,
            order_value, cuisine_type, delivery_time_mins,
            promo_code_used, is_reorder
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (order_id) DO NOTHING;
    """, tuple(row))

# Commit saves the inserts to the database, then close the connection to free up resources
conn.commit()
cursor.close()
conn.close()

print(f"Loaded {len(df)} rows into orders table.")
