import pandas as pd

def test_orders_not_empty():
    df = pd.read_parquet("data/silver/orders.parquet")
    assert len(df) > 0