
import csv

with open("members.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    members = list(reader)

age_counts = {}

for member in members:
    age = member["age"].strip()

    if age not in age_counts:
        age_counts[age] = 0

    age_counts[age] += 1

# List non-numeric age values
print("Non-numeric age values:")

for age, count in age_counts.items():
    if age == "" or not age.isdigit():
        print(f"{age if age else 'Blank'}: {count}")

print("\nImpossible ages:")

impossible_ages = ["999", "-5", "0"]

for age in impossible_ages:
    print(f"{age}: {age_counts.get(age, 0)}")

total_impossible = age_counts.get("999", 0) + age_counts.get("-5", 0)

print("\nTotal clearly impossible ages:", total_impossible)

# Decision log
print("\nDecision Log:")

print("1. Ages 999 and -5: Mark as invalid and investigate original records.")
print("2. Text ages and blanks: Convert recognizable text after validation; keep blanks as missing.")
