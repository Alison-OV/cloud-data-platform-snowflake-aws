import pandas as pd
import os

def clean_orders():
    df = pd.read_parquet("data/bronze/olist_orders_dataset.parquet")

    df = df.drop_duplicates(subset=["order_id"])

    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"]
    )

    df = df[df["order_status"] != "canceled"]

    df.to_parquet("data/silver/orders.parquet", index=False)


def run_silver():
    os.makedirs("data/silver", exist_ok=True)
    clean_orders()

if __name__ == "__main__":
    run_silver()