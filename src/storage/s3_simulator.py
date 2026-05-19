import pandas as pd
from src.config.settings import *

def get_s3_client():
    return boto3.client(
        's3',
        endpoint_url=S3_ENDPOINT,
        aws_access_key_id=ACCESS_KEY,
        aws_secret_access_key=SECRET_KEY
    )

def create_bucket():
    s3 = get_s3_client()
    buckets = s3.list_buckets()

    if BUCKET_NAME not in [b['Name'] for b in buckets['Buckets']]:
        s3.create_bucket(Bucket=BUCKET_NAME)