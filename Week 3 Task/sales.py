import pandas as pd
df = pd.read_csv("sales.csv")

df["Revenue"] = df["quantity"] * df["unit_price"]

#Q1
category_revenue = df.groupby("category")["Revenue"].sum()
print(category_revenue)
top_category = category_revenue.idxmax()
print("Highest Revenue Category: ", top_category)
print("Total Revenue: ", category_revenue.max())
#Q2

order_revenue = df.groupby(["order_id","region"])["Revenue"].sum().reset_index()
region_aov = order_revenue.groupby("region")["Revenue"].mean()
print(region_aov)
top_region = region_aov.idxmax()
print("Highest AOV Region: ", top_region)
print(f"Average Order Value:  {region_aov.max():.2f}")

#Q3
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["month"] = df["order_date"].dt.to_period("M")
monthly_sales = df.groupby(["product", "month"])["Revenue"].sum().reset_index()
monthly_sales["previous"] = monthly_sales.groupby("product")["Revenue"].shift(1)
declining = monthly_sales[monthly_sales["Revenue"] < monthly_sales["previous"]]
print(declining)

#Q4
monthly_revenue = df.groupby("month")["Revenue"].sum()
best_month = monthly_revenue.idxmax()
print("Highest Revenue Month: ", best_month.strftime("%b %Y"))
print("Total Revenue: ", monthly_revenue.max())

#Q5
region_category = df.groupby(["region", "category"])["Revenue"].sum().reset_index()
region_category = region_category.sort_values(["region", "Revenue"], ascending=[True, False])
top_3 = region_category.groupby("region").head(3)
print(top_3.to_string(index=False))