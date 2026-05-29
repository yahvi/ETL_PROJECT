from etl.emailer import send_email
from etl.extractor import extract
from etl.transformer import transform
from etl.loader import load
from etl.viz import create_visualization
from etl.azure_loader import upload_to_azure

# CSV File Path
csv_path = 'data/raw/dummy_data.csv'
# STEP 1 — Extract
df = extract(csv_path)

# STEP 2 — Transform
df = transform(df)

# STEP 3 — Load
load(df)
send_email()

# STEP 4 — Visualization
create_visualization(df)
upload_to_azure()

print("ETL Pipeline Completed Successfully.")