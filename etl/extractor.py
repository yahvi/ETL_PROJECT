import pandas as pd

def extract(csv_path):

    print("Extracting data...")

    df = pd.read_csv(csv_path)

    print(df.head())

    return df