from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv("AZURE_STORAGE_CONNECTION_STRING"))
print(os.getenv("AZURE_CONTAINER_NAME"))