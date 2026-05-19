from src.ingestion.download_kaggle import download_dataset
from src.bronze.load_bronze import upload_raw_to_s3
from src.silver.transform_silver import clean_orders
from src.gold.transform_gold import create_revenue_table

def run_pipeline():
    download_dataset()
    upload_raw_to_s3()
    clean_orders()
    create_revenue_table()

if __name__ == "__main__":
    run_pipeline()