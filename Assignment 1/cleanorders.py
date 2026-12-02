import csv
import pandas as pd
from pathlib import Path

raw = "data/raw/orders.csv"
output = Path("data/processed/orders_clean.csv")

records = []

with open(raw, encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    headers = next(reader)

    for line, row in enumerate(reader, start=2):
        flags = []

        if len(row) < len(headers):
            row += [""] * (len(headers) - len(row))
            flags.append("short_row")

        elif len(row) > len(headers):
            extra = "|".join(row[len(headers):])
            row = row[:len(headers)]
            flags.append("extra_fields")
        else:
            extra = ""

        records.append(dict(zip(headers, row)) | {
            "source_line": line,
            "extra_fields": extra,
            "quality_flags": ";".join(flags)
        })

df = pd.DataFrame(records)

# Handle missing values
missing = ["", "N/A", "?", "unknown", "NA", "null"]

for col in headers:
    df[col] = df[col].astype("string").str.strip()
    df[col] = df[col].replace(missing, pd.NA)

# Standardize city
df["city"] = df["city"].replace({"karachi": "Karachi"})

# Convert data types
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").astype("Int64")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Add quality flags
for i, row in df.iterrows():
    flags = [f for f in row["quality_flags"].split(";") if f]

    for col in ["quantity", "unit_price", "order_date", "status"]:
        if pd.isna(row[col]):
            flags.append(f"{col}_missing_or_invalid")

    if row["city"] == "KHI":
        flags.append("city_needs_confirmation")

    df.at[i, "quality_flags"] = ";".join(flags)

# Save cleaned data
output.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output, index=False)

print("Cleaning completed!")
print("Rows:", len(df))
print("Shape:", df.shape)
print("\nMissing values:")
print(df[headers].isna().sum())
print("\nSaved to:", output)
