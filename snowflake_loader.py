import snowflake.connector
import pandas as pd
import os

def load_to_snowflake():
    conn = snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
    )

    df = pd.read_parquet("data/gold/revenue_by_payment.parquet")

    cursor = conn.cursor()

    for _, row in df.iterrows():
        cursor.execute(
            f"""
            INSERT INTO revenue_table (payment_type, revenue)
            VALUES ('{row['payment_type']}', {row['payment_value']})
            """
        )

if __name__ == "__main__":
    load_to_snowflake()