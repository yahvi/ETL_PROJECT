import sqlite3


def load(df):

    print("Loading data into SQLite...")

    # Connect to SQLite database
    conn = sqlite3.connect(
        'data/processed/etl.db'
    )

    # Store dataframe into SQL table
    df.to_sql(
        'employees',
        conn,
        if_exists='replace',
        index=False
    )

    # Save changes
    conn.commit()

    # Close connection
    conn.close()

    print("SQLite loading completed.")