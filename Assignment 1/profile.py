import csv
import pandas as pd

file_path = "data/raw/orders.csv"

records = []

with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    headers = next(reader)
    expected_fields = len(headers)

    for line_number, row in enumerate(reader, start=2):
        original_field_count = len(row)

        if original_field_count < expected_fields:
            flag = f"Short row: missing {expected_fields - original_field_count} fields"
            row = row + [""] * (expected_fields - original_field_count)

            extra_fields = ""

        elif original_field_count > expected_fields:
            flag = f"Long row: {original_field_count - expected_fields} extra fields"
            extra_fields = str(row[expected_fields:])
            row = row[:expected_fields]

        else:
            flag = "OK"
            extra_fields = ""

        record = dict(zip(headers, row))

        record["source_line"] = line_number
        record["extra_fields"] = extra_fields
        record["row_structure_flag"] = flag

        records.append(record)

df = pd.DataFrame(records)

print("DATASET SHAPE:", df.shape)

print("\nMISSING VALUES:")
print(df[headers].replace("", pd.NA).isnull().sum())

print("\nDISTINCT VALUES:")
for column in headers:
    print(f"{column}: {df[column].nunique()}")

print("\nMALFORMED ROWS:")
print(
    df[df["row_structure_flag"] != "OK"][
        ["order_id", "source_line", "extra_fields", "row_structure_flag"]
    ].to_string(index=False)
)

print("\n" + "=" * 50)
print("DETAILED DATA INVESTIGATION")
print("=" * 50)

columns_to_check = [
    "city",
    "quantity",
    "unit_price",
    "order_date",
    "status",
    "category"
]

for column in columns_to_check:
    print(f"\n{column.upper()} VALUES:")
    print(df[column].value_counts(dropna=False).to_string())

print("\nCUSTOMER COLUMN COMPARISON:")
print(
    "Matching customer_id and customer_ref:",
    (df["customer_id"].str.strip() == df["customer_ref"].str.strip()).all()
)

print("\nCONSTANT COLUMN CHECK:")
for column in headers:
    print(
        column,
        "Unique values:",
        df[column].nunique(dropna=False)
    )

print("\nAFFECTED RECORDS:")

print("\nInvalid quantities:")
print(df[df["quantity"].isin(["N/A", "2o"])][
    ["order_id", "quantity"]
].to_string(index=False))

print("\nQuestion-mark prices:")
print(df[df["unit_price"] == "?"][
    ["order_id", "unit_price"]
].to_string(index=False))

print("\nRecords with missing dates or status:")
print(df[
    (df["order_date"] == "") |
    (df["status"] == "")
][["order_id", "order_date", "status"]].to_string(index=False))

print("\nDuplicate order IDs:", df["order_id"].duplicated().sum())

valid_dates = pd.to_datetime(df["order_date"], errors="coerce")
print("\nEarliest order date:", valid_dates.min())
print("Latest order date:", valid_dates.max())

numeric_prices = pd.to_numeric(df["unit_price"], errors="coerce")
print("\nNon-numeric or missing prices:", numeric_prices.isna().sum())
