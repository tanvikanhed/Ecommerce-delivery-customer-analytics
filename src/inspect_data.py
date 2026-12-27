
import os
import pandas as pd

# Location of original dataset files
DATA_PATH = "data/raw"

print("=" * 60)
print("OLIST DATASET INSPECTION")
print("=" * 60)

# Get all CSV files
files = [file for file in os.listdir(DATA_PATH) if file.endswith(".csv")]

print(f"\nTotal CSV files found: {len(files)}")

for file in files:
    file_path = os.path.join(DATA_PATH, file)

    df = pd.read_csv(file_path)

    print("\n" + "-" * 60)
    print(f"File: {file}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 3 records:")
    print(df.head(3))

print("\nDATASET INSPECTION COMPLETED")
