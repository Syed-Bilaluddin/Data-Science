import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("shop_monthly.csv")

d = df.groupby('region')['revenue_k'].sum()

# for Sorting revenue in descending order
d = d.sort_values(ascending=False)

plt.bar(d.index, d.values)

plt.ylim(0, d.max() * 1.1)

plt.xlabel('Region')
plt.ylabel('Total Revenue (Thousands)')

plt.title(f"{d.index[0]} Generates the Highest Revenue")

plt.show()

#3. What did the original chart make you believe?
#The original chart made regional revenue differences appear larger than they actually 
# were because the Y-axis started above zero instead of zero.