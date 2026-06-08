import pandas as pd
import datetime as dt

# Load data
df = pd.read_csv("outputs/cleaned_data.csv")

# Date conversion
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Today's date
today = df['InvoiceDate'].max() + dt.timedelta(days=1)

# RFM Analysis
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (today - x.max()).days,
    'InvoiceNo': 'count',
    'TotalPrice': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

# Save
rfm.to_csv("outputs/customer_segments.csv")

print("RFM Analysis completed")