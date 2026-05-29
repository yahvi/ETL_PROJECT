import pandas as pd


def extract(csv_path):

    print("Extracting data...")

    # Read CSV file
    df = pd.read_csv(csv_path)

    # Show first 5 rows
    print(df.head())

    # Return dataframe
    return df