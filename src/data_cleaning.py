
import os
import pandas as pd

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Date columns that need conversion
date_columns = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "olist_order_items_dataset.csv": [
        "shipping_limit_date"
    ],
    "olist_order_reviews_dataset.csv": [
        "review_creation_date",
        "review_answer_timestamp"
    ]
}

print("\n========== DATA CLEANING STARTED ==========\n")

for file in sorted(os.listdir(RAW_PATH)):

    if not file.endswith(".csv"):
        continue

    input_path = os.path.join(RAW_PATH, file)

    df = pd.read_csv(input_path)

    original_rows = len(df)

    print(f"\nProcessing: {file}")

    # 1. Remove completely duplicated rows.
    # No original source file is modified.
    duplicate_count = df.duplicated().sum()

    if duplicate_count > 0:
        df = df.drop_duplicates()

    print("Exact duplicate rows removed:", duplicate_count)

    # 2. Convert date columns into datetime format.
    if file in date_columns:

        for column in date_columns[file]:

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    # 3. Handle missing product categories.
    if file == "olist_products_dataset.csv":

        df["product_category_name"] = (
            df["product_category_name"].fillna("Unknown")
        )

    # 4. Preserve missing delivery dates and review comments.
    # These missing values have business meaning.

    # 5. Save cleaned dataset.
    output_path = os.path.join(
        PROCESSED_PATH,
        file
    )

    df.to_csv(output_path, index=False)

    print("Original rows:", original_rows)
    print("Final rows:", len(df))
    print("Missing values remaining:", df.isnull().sum().sum())
    print("Saved to:", output_path)

print("\n========== DATA CLEANING COMPLETED ==========")
