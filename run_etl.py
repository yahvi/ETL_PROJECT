from etl.extractor import extract
from etl.transformer import transform
from etl.loader import load
from etl.viz import create_visualization

# Optional Imports
try:
    from etl.emailer import send_email
except:
    send_email = None

try:
    from etl.azure_loader import upload_to_azure
except:
    upload_to_azure = None

# CSV File Path
csv_path = "data/raw/dummy_data.csv"

# STEP 1 — Extract
df = extract(csv_path)

# STEP 2 — Transform
df = transform(df)

# STEP 3 — Load
load(df)

# STEP 4 — Visualization
create_visualization(df)

# STEP 5 — Azure Upload (Optional)
if upload_to_azure:
    try:
        upload_to_azure()
    except Exception as e:
        print("Azure Upload Skipped:", e)

# STEP 6 — Email (Optional)
if send_email:
    try:
        send_email()
    except Exception as e:
        print("Email Skipped:", e)

print("ETL Pipeline Completed Successfully.")