import pandas as pd

DATA_PATH = "data/processed"

# Load datasets
orders = pd.read_csv(f"{DATA_PATH}/olist_orders_dataset.csv")
reviews = pd.read_csv(f"{DATA_PATH}/olist_order_reviews_dataset.csv")

# Convert dates
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Keep valid delivered orders
delivered = orders[
    orders["order_status"] == "delivered"
].dropna(subset=[
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]).copy()

# Calculate delivery difference
delivered["delay_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

delivered["delivery_status"] = delivered["delay_days"].apply(
    lambda x: "Late" if x > 0 else "On Time"
)

# Aggregate reviews to one record per order
order_reviews = reviews.groupby("order_id").agg(
    average_review_score=("review_score", "mean"),
    review_records=("review_score", "count")
).reset_index()

# Join reviews with delivery data
analysis = delivered.merge(
    order_reviews,
    on="order_id",
    how="inner"
)

# Compare late and on-time orders
comparison = analysis.groupby("delivery_status").agg(
    total_orders=("order_id", "nunique"),
    average_rating=("average_review_score", "mean"),
    average_delivery_difference=("delay_days", "mean")
).reset_index()

print("\n========== CUSTOMER EXPERIENCE ANALYSIS ==========\n")

print("DELIVERY STATUS VS CUSTOMER RATINGS")
print(comparison.round(2).to_string(index=False))

# Rating categories
analysis["rating_category"] = analysis["average_review_score"].apply(
    lambda x: "Low (1-2)" if x <= 2
    else "Neutral (3)" if x == 3
    else "High (4-5)"
)

print("\nRATING DISTRIBUTION BY DELIVERY STATUS")

rating_analysis = pd.crosstab(
    analysis["delivery_status"],
    analysis["rating_category"],
    normalize="index"
) * 100

print(rating_analysis.round(2).to_string())

print("\nOrders included in review analysis:", analysis["order_id"].nunique())

print("\n========== ANALYSIS COMPLETED ==========")