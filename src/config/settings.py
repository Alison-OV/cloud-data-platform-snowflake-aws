import os
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = os.getenv("DATA_PATH")
BUCKET_NAME = os.getenv("S3_BUCKET")

S3_ENDPOINT = "https://localstack:9000"
ACCESS_KEY = "admin"
SECRET_KEY = "password123"
