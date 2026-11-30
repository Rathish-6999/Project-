import pandas as pd

# Load orders.csv
df = pd.read_csv("orders.csv")

# Find missing values
print("Missing Values:")
print(df.isna().sum())

# Find duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated())

# Count missing values and duplicates
missing = df["amount"].isna().sum()
duplicates = df.duplicated().sum()

print("\nMissing: amount", missing, "| Duplicates:", duplicates)

# Remove duplicate rows
df = df.drop_duplicates()

# Convert amount into numeric
df["amount"] = pd.to_numeric(df["amount"])

# Find median and fill missing amount
median_value = df["amount"].median()
df["amount"] = df["amount"].fillna(median_value)

print("\nMedian used:", median_value)

# Convert order_id into string
df["order_id"] = df["order_id"].astype(str)

# Group by customer_id and aggregate
result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)

# Print final result
print("\nCustomer Order Summary:")
print(result)
