
import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass
from pathlib import Path

# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

DB_USER = "root"
DB_PASSWORD = getpass("Enter MySQL root password: ")
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "ecommerce_intelligence"

DATA_PATH = Path("data/processed")

# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(connection_url)

# ==========================================
# 3. CSV FILES AND IMPORT ORDER
# ==========================================

tables = {
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv"
}

# ==========================================
# 4. DATE COLUMNS
# ==========================================

date_columns = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "order_items": [
        "shipping_limit_date"
    ],
    "reviews": [
        "review_creation_date",
        "review_answer_timestamp"
    ]
}

# ==========================================
# 5. IMPORT PROCESS
# ==========================================

print("\n========== MYSQL DATA IMPORT ==========\n")

try:
    with engine.connect() as connection:
        connection.exec_driver_sql("SELECT 1")

    print("MySQL connection successful.")

    for table_name, filename in tables.items():

        file_path = DATA_PATH / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"CSV file not found: {file_path}"
            )

        print(f"\nImporting table: {table_name}")

        df = pd.read_csv(file_path)

        # Correct original Olist column spellings
        if table_name == "products":
            df = df.rename(columns={
                "product_name_lenght": "product_name_length",
                "product_description_lenght": "product_description_length"
            })

        # Convert date columns
        if table_name in date_columns:
            for col in date_columns[table_name]:
                df[col] = pd.to_datetime(
                    df[col],
                    errors="coerce"
                )

        # Insert records into existing table
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
            index=False,
            chunksize=1000,
            method="multi"
        )

        print(f"Successfully imported {len(df):,} records.")

    print("\n========== ALL IMPORTS COMPLETED ==========")

except Exception as error:
    print("\n========== IMPORT FAILED ==========")
    print(error)
    print("\nDo not rerun the import until we check which tables succeeded.")

finally:
    engine.dispose()
