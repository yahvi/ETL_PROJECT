def transform(df):

    print("Transforming data...")

    # Convert column names to lowercase
    df.columns = [col.lower() for col in df.columns]

    # Remove missing values
    df = df.dropna()

    # Remove duplicate rows
    df = df.drop_duplicates()

    print(df.head())

    return df