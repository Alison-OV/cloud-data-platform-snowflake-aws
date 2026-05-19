def check_not_empty(df, name):
    assert len(df) > 0, f"{name} is empty"

def check_no_duplicates(df, col):
    assert df[col].is_unique, f"Duplicates found in {col}"