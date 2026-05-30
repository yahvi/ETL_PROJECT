import sqlite3

def load(df):
    print("Loading data into SQLite...")

    conn = sqlite3.connect("data/processed/etl.db")

    df.to_sql(
        "employees",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Data loaded successfully.")