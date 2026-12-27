
import os
import pandas as pd

DATA_PATH = "data/raw"

files = [f for f in os.listdir(DATA_PATH) if f.endswith(".csv")]

print("\n========== DATA QUALITY REPORT ==========\n")

for file in sorted(files):

    path = os.path.join(DATA_PATH, file)
    df = pd.read_csv(path)

    print("\n" + "=" * 60)
    print("TABLE:", file)
    print("=" * 60)

    # 1. Dataset dimensions
    print("\nRows and columns:", df.shape)

    # 2. Missing values
    missing = df.isnull().sum()
    missing = missing[missing > 0]

    print("\nMissing values:")
    if missing.empty:
        print("No missing values found.")
    else:
        print(missing)

    # 3. Duplicate records
    duplicates = df.duplicated().sum()
    print("\nDuplicate rows:", duplicates)

    # 4. Column data types
    print("\nColumn data types:")
    print(df.dtypes)

    # 5. Unique values
    print("\nUnique values per column:")
    print(df.nunique())

print("\n========== QUALITY CHECK COMPLETED ==========")
