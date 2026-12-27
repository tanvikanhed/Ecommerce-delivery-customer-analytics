
import os
import pandas as pd

RAW_PATH = "data/raw"
CLEAN_PATH = "data/processed"

print("\n========== CLEANING VALIDATION ==========\n")

# 1. Compare original and cleaned row counts
print("1. ROW COUNT VALIDATION")

for file in sorted(os.listdir(RAW_PATH)):

    if not file.endswith(".csv"):
        continue

    original = pd.read_csv(os.path.join(RAW_PATH, file))
    cleaned = pd.read_csv(os.path.join(CLEAN_PATH, file))

    print(f"\n{file}")
    print("Original rows:", len(original))
    print("Cleaned rows:", len(cleaned))
    print("Rows removed:", len(original) - len(cleaned))

# 2. Check important primary identifiers
print("\n\n2. UNIQUE ID VALIDATION")

key_columns = {
    "olist_customers_dataset.csv": "customer_id",
    "olist_orders_dataset.csv": "order_id",
    "olist_products_dataset.csv": "product_id",
    "olist_sellers_dataset.csv": "seller_id"
}

for file, key in key_columns.items():

    df = pd.read_csv(os.path.join(CLEAN_PATH, file))

    print(f"\n{file}")
    print("Total records:", len(df))
    print("Unique IDs:", df[key].nunique())
    print("Duplicate IDs:", df[key].duplicated().sum())

# 3. Check date columns
print("\n\n3. DATE VALIDATION")

orders = pd.read_csv(
    os.path.join(CLEAN_PATH, "olist_orders_dataset.csv")
)

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:

    converted = pd.to_datetime(
        orders[col],
        errors="coerce"
    )

    print(f"\n{col}")
    print("Missing / invalid dates:", converted.isna().sum())
    print("Successfully parsed dates:", converted.notna().sum())

# 4. Check product categories
print("\n\n4. PRODUCT CATEGORY VALIDATION")

products = pd.read_csv(
    os.path.join(CLEAN_PATH, "olist_products_dataset.csv")
)

print("Unknown categories:",
      (products["product_category_name"] == "Unknown").sum())

print("Remaining missing categories:",
      products["product_category_name"].isna().sum())

print("\n========== VALIDATION COMPLETED ==========")
