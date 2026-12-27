
import pandas as pd

DATA_PATH = "data/raw"

# Load required datasets
orders = pd.read_csv(f"{DATA_PATH}/olist_orders_dataset.csv")
reviews = pd.read_csv(f"{DATA_PATH}/olist_order_reviews_dataset.csv")
customers = pd.read_csv(f"{DATA_PATH}/olist_customers_dataset.csv")

print("\n========== ORDER STATUS ANALYSIS ==========\n")

print(orders["order_status"].value_counts(dropna=False))

print("\n========== MISSING DELIVERY DATES BY STATUS ==========\n")

print(
    orders.groupby("order_status")[
        [
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ]
    ].apply(lambda x: x.isnull().sum())
)

print("\n========== REVIEW ID INVESTIGATION ==========\n")

print("Total review records:", len(reviews))
print("Unique review IDs:", reviews["review_id"].nunique())
print("Repeated review ID records:",
      reviews["review_id"].duplicated().sum())

print("\nOrders with multiple review records:")

review_counts = reviews.groupby("order_id").size()

print("Orders having more than one review:",
      (review_counts > 1).sum())

print("\n========== CUSTOMER INVESTIGATION ==========\n")

print("Customer records:", len(customers))
print("Unique customer IDs:", customers["customer_id"].nunique())
print("Unique customer identities:",
      customers["customer_unique_id"].nunique())

print("\n========== INVESTIGATION COMPLETED ==========")
