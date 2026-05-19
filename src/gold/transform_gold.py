import pandas as pd
import os

def revenue_by_state():
    orders = pd.read_parquet("data/silver/orders.parquet")
    payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

    df = orders.merge(payments, on="order_id")

    result = df.groupby("payment_type")["payment_value"].sum().reset_index()

    result.to_parquet("data/gold/revenue_by_payment.parquet", index=False)


def run_gold():
    os.makedirs("data/gold", exist_ok=True)
    revenue_by_state()

if __name__ == "__main__":
    run_gold()