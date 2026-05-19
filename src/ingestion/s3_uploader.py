import os
from src.utils.aws_client import get_s3_client

BUCKET = "olist-landing"

def upload_raw():
    s3 = get_s3_client()

    for file in os.listdir("data/raw"):
        if file.endswith(".csv"):
            s3.upload_file(
                f"data/raw/{file}",
                BUCKET,
                f"raw/{file}"
            )

if __name__ == "__main__":
    upload_raw()