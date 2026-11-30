import csv
import pandas as pd
from pathlib import Path

RAW_FILE = Path("data/raw/orders.csv")
OUTPUT_FILE = Path("data/processed/orders_clean.csv")

records = []

with open(RAW_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    headers = next(reader)
    expected_fields = len(headers)

    for line_number, row in enumerate(reader, start=2):

        original_count = len(row)
        flags = []
        extra_fields = ""

        if original_count < expected_fields:
            missing_count = expected_fields - original_count
            row = row + [""] * missing_count
            flags.append("short_row")

        elif original_count > expected_fields:
            extra_fields = "|".join(row[expected_fields:])
            row = row[:expected_fields]
            flags.append("extra_fields")

        record = dict(zip(headers, row))

        record["source_line"] = line_number
        record["extra_fields"] = extra_fields

        records.append(record)

        record["quality_flags"] = flags


df = pd.DataFrame(records)


missing_values = ["", "N/A", "?", "unknown"]

for column in headers:
    df[column] = df[column].astype("string").str.strip()
    df[column] = df[column].replace(missing_values, pd.NA)


df["city"] = df["city"].replace({
    "karachi": "Karachi"
})



df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
).astype("Int64")


df["unit_price"] = pd.to_numeric(
    df["unit_price"],
    errors="coerce"
)


df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="%Y-%m-%d",
    errors="coerce"
)


for index, row in df.iterrows():

    flags = row["quality_flags"]

    if pd.isna(row["quantity"]):
        flags.append("quantity_missing_or_invalid")

    if pd.isna(row["unit_price"]):
        flags.append("unit_price_missing_or_invalid")

    if pd.isna(row["order_date"]):
        flags.append("order_date_missing_or_invalid")

    if pd.isna(row["status"]):
        flags.append("status_missing")

    if row["city"] == "KHI":
        flags.append("city_abbreviation_needs_confirmation")

    df.at[index, "quality_flags"] = ";".join(flags)


OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)


df.to_csv(OUTPUT_FILE, index=False, na_rep="")


print("CLEANING COMPLETED")

print("\nRows:", len(df))

print("\nOutput file:", OUTPUT_FILE)

print("\nQuality flags:")
print(
    df["quality_flags"]
    .value_counts()
    .to_string()
)

print("\nMissing values after cleaning:")
print(df[headers].isna().sum())

print("\nCleaned dataset shape:", df.shape)
