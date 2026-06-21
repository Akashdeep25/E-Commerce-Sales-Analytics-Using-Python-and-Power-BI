import pandas as pd
import numpy as np
import os

print("=" * 50)
print("E-COMMERCE DATA CLEANING STARTED")
print("=" * 50)

# =====================================================
# PATHS
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "raw",
    "ecommerce_sales_34500.csv"
)

CLEAN_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "cleaned",
    "cleaned_ecommerce_sales.csv"
)

print("\nReading Dataset...")
print(RAW_FILE)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(RAW_FILE)

print("\nDataset Loaded Successfully")
print("Rows :", df.shape[0])
print("Columns :", df.shape[1])

# =====================================================
# BASIC INFORMATION
# =====================================================

print("\nDATASET INFO")
print(df.info())

print("\nCOLUMN NAMES")
print(df.columns.tolist())

# =====================================================
# MISSING VALUES
# =====================================================

print("\nMISSING VALUES")
print(df.isnull().sum())

# =====================================================
# DUPLICATES
# =====================================================

duplicates = df.duplicated().sum()

print("\nDUPLICATES FOUND :", duplicates)

df = df.drop_duplicates()

print("Rows After Removing Duplicates :", len(df))

# =====================================================
# STANDARDIZE COLUMN NAMES
# =====================================================

df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(" ", "_")
)

print("\nSTANDARDIZED COLUMN NAMES")
print(df.columns.tolist())

# =====================================================
# DATE CONVERSION
# =====================================================

if "order_date" in df.columns:
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

# =====================================================
# STANDARDIZE TEXT COLUMNS
# =====================================================

text_columns = [
    "category",
    "region",
    "payment_method",
    "customer_gender"
]

for col in text_columns:
    if col in df.columns:
        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
            .str.title()
        )

# =====================================================
# NUMERIC COLUMNS
# =====================================================

numeric_columns = [
    "price",
    "discount",
    "quantity",
    "total_amount",
    "shipping_cost",
    "profit_margin",
    "customer_age",
    "delivery_time_days"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

# =====================================================
# HANDLE NULL VALUES
# =====================================================

if "discount" in df.columns:
    df["discount"] = df["discount"].fillna(0)

if "shipping_cost" in df.columns:
    df["shipping_cost"] = df["shipping_cost"].fillna(0)

if "profit_margin" in df.columns:
    df["profit_margin"] = df["profit_margin"].fillna(
        df["profit_margin"].mean()
    )

df = df.dropna()

# =====================================================
# REMOVE INVALID VALUES
# =====================================================

if "total_amount" in df.columns:
    df = df[df["total_amount"] >= 0]

if "quantity" in df.columns:
    df = df[df["quantity"] > 0]

if "price" in df.columns:
    df = df[df["price"] >= 0]

# =====================================================
# AGE GROUP CREATION
# =====================================================

if "customer_age" in df.columns:

    def age_group(age):

        if age <= 25:
            return "18-25"

        elif age <= 35:
            return "26-35"

        elif age <= 45:
            return "36-45"

        elif age <= 55:
            return "46-55"

        else:
            return "56+"

    df["age_group"] = df["customer_age"].apply(age_group)

# =====================================================
# DATE FEATURES
# =====================================================

if "order_date" in df.columns:

    df["year"] = df["order_date"].dt.year

    df["month"] = df["order_date"].dt.month_name()

    df["quarter"] = df["order_date"].dt.quarter

    df["day_name"] = df["order_date"].dt.day_name()

# =====================================================
# RENAME COLUMNS
# =====================================================

rename_dict = {
    "total_amount": "sales",
    "profit_margin": "profit_percentage",
    "delivery_time_days": "delivery_days"
}

existing_columns = {
    k: v
    for k, v in rename_dict.items()
    if k in df.columns
}

df = df.rename(columns=existing_columns)

# =====================================================
# FINAL CHECK
# =====================================================

print("\nFINAL SHAPE")
print(df.shape)

print("\nFINAL COLUMNS")
print(df.columns.tolist())

print("\nFIRST 5 ROWS")
print(df.head())

# =====================================================
# SAVE CLEAN DATASET
# =====================================================

os.makedirs(
    os.path.dirname(CLEAN_FILE),
    exist_ok=True
)

df.to_csv(
    CLEAN_FILE,
    index=False
)

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED")
print("=" * 50)

print("\nCleaned Dataset Saved At:")
print(CLEAN_FILE)

print("\nTotal Records :", len(df))
print("Total Columns :", len(df.columns))