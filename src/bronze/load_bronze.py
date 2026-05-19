import pandas as pd
import os
from datetime import datetime

def run_bronze():
    os.makedirs("data/bronze", exist_ok=True)

    for file in os.listdir("data/raw"):
        if file.endswith(".csv"):
            df = pd.read_csv(f"data/raw/{file}")

            df["ingestion_date"] = datetime.now()

            output = f"data/bronze/{file.replace('.csv','.parquet')}"
            df.to_parquet(output, index=False)

if __name__ == "__main__":
    run_bronze()