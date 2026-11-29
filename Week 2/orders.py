import csv

with open("orders.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    orders = list(reader)

raw_counts = {}

for order in orders:
    city = order["city"]

    if city in raw_counts:
        raw_counts[city] += 1
    else:
        raw_counts[city] = 1

print("Raw city counts:", raw_counts)

clean_counts = {}

for order in orders:
    city = order["city"].strip().lower()

    if city in clean_counts:
        clean_counts[city] += 1
    else:
        clean_counts[city] = 1

print("Clean city counts:", clean_counts)

clean_counts = {}

for order in orders:
    city = order["city"].strip().lower()

    # KHI is a commonly used abbreviation for Karachi,
    # so standardize it as karachi.
    if city == "khi":
        city = "karachi"

    if city in clean_counts:
        clean_counts[city] += 1
    else:
        clean_counts[city] = 1

print(clean_counts)