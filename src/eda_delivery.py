
import pandas as pd

DATA_PATH = "data/processed"

# Load datasets
orders = pd.read_csv(f"{DATA_PATH}/olist_orders_dataset.csv")
items = pd.read_csv(f"{DATA_PATH}/olist_order_items_dataset.csv")
reviews = pd.read_csv(f"{DATA_PATH}/olist_order_reviews_dataset.csv")

# Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

print("\n========== E-COMMERCE BUSINESS ANALYSIS ==========\n")

# 1. Total orders
total_orders = orders["order_id"].nunique()

# 2. Revenue and average order value
total_revenue = items["price"].sum()
orders_with_items = items["order_id"].nunique()

average_order_value = total_revenue / orders_with_items

# 3. Order status
delivered_orders = orders[
    orders["order_status"] == "delivered"
]

cancelled_orders = orders[
    orders["order_status"] == "canceled"
]

cancelled_percentage = (
    len(cancelled_orders) / total_orders
) * 100

# 4. Investigate delivered status/date mismatch
missing_delivery_date = delivered_orders[
    delivered_orders["order_delivered_customer_date"].isna()
]

print("Delivered status but missing delivery date:",
      len(missing_delivery_date))

# 5. Valid delivered records for delivery analysis
valid_deliveries = delivered_orders.dropna(
    subset=[
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
        "order_purchase_timestamp"
    ]
).copy()

# Calculate actual delivery time
valid_deliveries["delivery_days"] = (
    valid_deliveries["order_delivered_customer_date"]
    - valid_deliveries["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Calculate delivery delay
valid_deliveries["delay_days"] = (
    valid_deliveries["order_delivered_customer_date"]
    - valid_deliveries["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

late_orders = valid_deliveries[
    valid_deliveries["delay_days"] > 0
]

on_time_orders = valid_deliveries[
    valid_deliveries["delay_days"] <= 0
]

delivery_denominator = len(valid_deliveries)

late_rate = len(late_orders) / delivery_denominator * 100
on_time_rate = len(on_time_orders) / delivery_denominator * 100

average_delivery_days = valid_deliveries["delivery_days"].mean()

# 6. Customer rating
average_rating = reviews["review_score"].mean()

# 7. Display KPIs
print("\n========== BUSINESS KPI RESULTS ==========\n")

print(f"Total orders: {total_orders:,}")
print(f"Total product revenue: R$ {total_revenue:,.2f}")
print(f"Orders with items: {orders_with_items:,}")
print(f"Average order value: R$ {average_order_value:,.2f}")

print(f"\nDelivered orders (status): {len(delivered_orders):,}")
print(f"Valid delivery records: {delivery_denominator:,}")
print(f"Late orders: {len(late_orders):,}")
print(f"On-time orders: {len(on_time_orders):,}")

print(f"\nOn-time delivery rate: {on_time_rate:.2f}%")
print(f"Late delivery rate: {late_rate:.2f}%")
print(f"Average delivery time: {average_delivery_days:.2f} days")

print(f"\nCancelled orders: {len(cancelled_orders):,}")
print(f"Cancellation rate: {cancelled_percentage:.2f}%")

print(f"\nAverage customer rating: {average_rating:.2f}/5")

print("\n========== ANALYSIS COMPLETED ==========")
