from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

import os

load_dotenv(dotenv_path='.env')

def upload_to_azure():

    print("Uploading reports to Azure Blob Storage...")

    connection_string = os.getenv(
        'AZURE_STORAGE_CONNECTION_STRING'
    )

    container_name = os.getenv(
        'AZURE_CONTAINER_NAME'
    )

    blob_service_client = BlobServiceClient.from_connection_string(
        connection_string
    )

    container_client = blob_service_client.get_container_client(
        container_name
    )

    # Upload HTML report
    with open('reports/report.html', 'rb') as data:

        container_client.upload_blob(
            name='report.html',
            data=data,
            overwrite=True
        )

    # Upload PNG chart
    with open('reports/summary.png', 'rb') as data:

        container_client.upload_blob(
            name='summary.png',
            data=data,
            overwrite=True
        )

    print("Files uploaded successfully.")