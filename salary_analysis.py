import pandas as pd
df = pd.read_csv("salaries.csv")
salary = df["monthly_salary_pkr"]

print("Original Data")

print(f"Mean: {salary.mean():.2f}")
print("Median:", salary.median())
print(f"Standard Deviation: {salary.std():.2f}")

executive_salary = pd.concat([salary, pd.Series([5000000])], ignore_index=True)

print("After Adding Executive")

print(f"Mean: {executive_salary.mean():.2f}")
print("Median:", executive_salary.median())
print(f"Standard Deviation: {executive_salary.std():.2f}")