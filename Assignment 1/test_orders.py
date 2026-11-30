import pandas as pd

file_path = "data/processed/orders_clean.csv"

df = pd.read_csv(file_path)

assert len(df) == 200

assert df["order_id"].is_unique

valid_quantities = df["quantity"].dropna()
assert valid_quantities.between(1, 4).all()

valid_prices = df["unit_price"].dropna()
assert (valid_prices > 0).all()

valid_categories = [
    "Fashion",
    "Home",
    "Electronics",
    "Grocery"
]
assert df["category"].isin(valid_categories).all()

assert (
    df["customer_id"].fillna("")
    == df["customer_ref"].fillna("")
).all()

valid_cities = [
    "Karachi",
    "Lahore",
    "Islamabad",
    "KHI"
]
assert df["city"].isin(valid_cities).all()

# Test 8: Both malformed records must be preserved
assert "short_row" in df.loc[
    df["order_id"] == 1040, "quality_flags"
].iloc[0]

assert "extra_fields" in df.loc[
    df["order_id"] == 1121, "quality_flags"
].iloc[0]

print("ALL 8 TESTS PASSED")
