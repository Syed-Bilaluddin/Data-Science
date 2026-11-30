import csv

file_path = "data/raw/orders.csv"

with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    for line_number, row in enumerate(reader, start=1):
        if len(row) != 10:
            print(f"Line: {line_number}")
            print(f"Fields: {len(row)}")
            print(f"Row: {row}")
            print("-" * 50)