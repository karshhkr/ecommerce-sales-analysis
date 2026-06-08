import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("outputs/cleaned_data.csv")

# Convert date
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Monthly Revenue
df['Month'] = df['InvoiceDate'].dt.to_period('M')

monthly_revenue = df.groupby('Month')['TotalPrice'].sum()

plt.figure(figsize=(12,6))

monthly_revenue.plot()

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.savefig("outputs/revenue_trend.png")

# Top Products
top_products = df.groupby('Description')['TotalPrice'].sum() \
                 .sort_values(ascending=False) \
                 .head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top Products")

plt.savefig("outputs/top_products.png")

print("Analysis completed")