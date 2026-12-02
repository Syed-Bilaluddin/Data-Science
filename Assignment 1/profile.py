import csv
import pandas as pd

records = []

with open("data/raw/orders.csv", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    headers = next(reader)

    for line, row in enumerate(reader, start=2):
        flag = "OK"
        extra = ""

        if len(row) < len(headers):
            flag = "Short row"
            row += [""] * (len(headers) - len(row))

        elif len(row) > len(headers):
            flag = "Long row"
            extra = str(row[len(headers):])
            row = row[:len(headers)]

        record = dict(zip(headers, row))
        record["line"] = line
        record["flag"] = flag
        record["extra"] = extra
        records.append(record)

df = pd.DataFrame(records)

print("SHAPE:", df.shape)

print("\nMISSING VALUES:")
print(df[headers].replace("", pd.NA).isna().sum())

print("\nDISTINCT VALUES:")
print(df[headers].nunique())

print("\nMALFORMED ROWS:")
print(df[df["flag"] != "OK"][["line", "flag", "extra"]])

print("\nCOLUMN VALUES:")
for col in ["city", "quantity", "unit_price", "order_date",
            "status", "category"]:
    print(f"\n{col}:")
    print(df[col].value_counts(dropna=False))

print("\nCUSTOMER COLUMNS MATCH:",
      (df["customer_id"] == df["customer_ref"]).all())

print("\nDUPLICATE ORDER IDs:", df["order_id"].duplicated().sum())

print("\nNON-NUMERIC QUANTITIES:")
print(pd.to_numeric(df["quantity"], errors="coerce").isna().sum())

print("\nNON-NUMERIC PRICES:")
print(pd.to_numeric(df["unit_price"], errors="coerce").isna().sum())

print("\nINVALID DATES:")
print(pd.to_datetime(df["order_date"], errors="coerce").isna().sum())
