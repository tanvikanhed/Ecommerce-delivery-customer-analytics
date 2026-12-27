import pandas as pd

DATA_PATH = "data/processed"

# Load datasets
orders = pd.read_csv(f"{DATA_PATH}/olist_orders_dataset.csv")
customers = pd.read_csv(f"{DATA_PATH}/olist_customers_dataset.csv")

# Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Keep valid delivered orders
delivered = orders[
    (orders["order_status"] == "delivered")
].dropna(
    subset=[
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
).copy()

# Calculate delay
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

delivered["delivery_status"] = delivered["delay_days"].apply(
    lambda x: "Late" if x > 0 else "On Time"
)

# Add purchase month
delivered["purchase_month"] = (
    delivered["order_purchase_timestamp"].dt.to_period("M").astype(str)
)

print("\n========== DELIVERY DELAY ANALYSIS ==========\n")

# 1. Monthly delivery performance
monthly = delivered.groupby("purchase_month").agg(
    total_orders=("order_id", "nunique"),
    late_orders=("delivery_status", lambda x: (x == "Late").sum()),
    average_delay=("delay_days", "mean")
).reset_index()

monthly["late_rate"] = (
    monthly["late_orders"] / monthly["total_orders"] * 100
)

print("MONTHLY DELIVERY PERFORMANCE")
print(monthly.round(2).to_string(index=False))

# 2. Customer state performance
delivery_customer = delivered.merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

state_analysis = delivery_customer.groupby("customer_state").agg(
    total_orders=("order_id", "nunique"),
    late_orders=("delivery_status", lambda x: (x == "Late").sum()),
    average_delay=("delay_days", "mean")
).reset_index()

state_analysis["late_rate"] = (
    state_analysis["late_orders"] / state_analysis["total_orders"] * 100
)

state_analysis = state_analysis.sort_values(
    "late_rate", ascending=False
)

print("\nCUSTOMER STATE DELIVERY PERFORMANCE")
print(state_analysis.round(2).to_string(index=False))

print("\n========== ANALYSIS COMPLETED ==========")