
import pandas as pd

# Load cleaned orders and customers datasets
orders = pd.read_csv("cleaned_orders.csv")
customers = pd.read_csv("customers.csv")

# Inner Join
inner = pd.merge(orders, customers, on="customer_id", how="inner")

print("Inner Join:")
print(inner)
print("Inner join rows:", len(inner))

# Left Join - Find customers with no orders
left = pd.merge(customers, orders, on="customer_id", how="left")

no_orders = left[left["order_id"].isna()]

print("\nCustomers with No Orders:")
print(no_orders[["customer_id", "name"]])

# Outer Join - Find orders without customer records
outer = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="outer",
    indicator=True
)

missing_customer = outer[outer["_merge"] == "left_only"]

print("\nOrders Without Customer Records:")
print(missing_customer[["customer_id", "order_id"]])

# Explain join types
print("\nExplanation:")
print("1. Inner Join: Returns only matching records from both datasets.")
print("2. Left Join: Returns all records from the left dataset and matching records from the right.")
print("3. Outer Join: Returns all records from both datasets, including non-matching records.")
