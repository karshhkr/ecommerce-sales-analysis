import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/ecommerce.csv", encoding='ISO-8859-1')

print(df.head())

# Null values
print(df.isnull().sum())

# Remove null customer IDs
df = df.dropna(subset=['CustomerID'])

# Remove duplicates
df = df.drop_duplicates()

# Convert date
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Total Price
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

# Remove negative values
df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]

# Save cleaned data
df.to_csv("outputs/cleaned_data.csv", index=False)

print("Data cleaning completed")