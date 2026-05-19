from src.utils.aws_client import get_s3_client

BUCKETS = [
    "olist-landing",
    "olist-datalake-bronze",
    "olist-datalake-silver",
    "olist-datalake-gold"
]

def create_buckets():
    s3 = get_s3_client()

    existing = [b["Name"] for b in s3.list_buckets()["Buckets"]]

    for bucket in BUCKETS:
        if bucket not in existing:
            s3.create_bucket(Bucket=bucket)

if __name__ == "__main__":
    create_buckets()