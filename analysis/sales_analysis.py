import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==============================
# LOAD CLEANED DATA
# ==============================

df = pd.read_csv(
    "dataset/cleaned/cleaned_ecommerce_sales.csv"
)

print("=" * 50)
print("E-COMMERCE SALES ANALYSIS")
print("=" * 50)

# ==============================
# BASIC INFO
# ==============================

print("\nRows and Columns")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())

# ==============================
# KPIs
# ==============================

total_sales = df["sales"].sum()

total_orders = df["order_id"].nunique()

total_customers = df["customer_id"].nunique()

total_quantity = df["quantity"].sum()

avg_order_value = total_sales / total_orders

print("\nTOTAL SALES :", round(total_sales, 2))
print("TOTAL ORDERS :", total_orders)
print("TOTAL CUSTOMERS :", total_customers)
print("TOTAL QUANTITY :", total_quantity)
print("AVG ORDER VALUE :", round(avg_order_value, 2))

# ==============================
# SALES BY CATEGORY
# ==============================

category_sales = (
    df.groupby("category")["sales"]
      .sum()
      .sort_values(ascending=False)
)

print("\nSales By Category")
print(category_sales)

# ==============================
# SALES BY REGION
# ==============================

region_sales = (
    df.groupby("region")["sales"]
      .sum()
      .sort_values(ascending=False)
)

print("\nSales By Region")
print(region_sales)

# ==============================
# PAYMENT METHOD ANALYSIS
# ==============================

payment_sales = (
    df.groupby("payment_method")["sales"]
      .sum()
      .sort_values(ascending=False)
)

print("\nSales By Payment Method")
print(payment_sales)

# ==============================
# TOP 10 PRODUCTS
# ==============================

top_products = (
    df.groupby("product_id")["sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 Products")
print(top_products)

# ==============================
# MONTHLY SALES
# ==============================

monthly_sales = (
    df.groupby("month")["sales"]
      .sum()
)

print("\nMonthly Sales")
print(monthly_sales)

# ==============================
# CREATE VISUALIZATION FOLDER
# ==============================

os.makedirs(
    "visualization",
    exist_ok=True
)

# ==============================
# CATEGORY SALES CHART
# ==============================

plt.figure(figsize=(8,5))

category_sales.plot(kind="bar")

plt.title("Sales by Category")

plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(
    "visualization/category_sales.png"
)

plt.close()

# ==============================
# REGION SALES CHART
# ==============================

plt.figure(figsize=(8,5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")

plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(
    "visualization/region_sales.png"
)

plt.close()

# ==============================
# PAYMENT METHOD PIE CHART
# ==============================

plt.figure(figsize=(8,8))

payment_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title("Payment Method Distribution")

plt.tight_layout()

plt.savefig(
    "visualization/payment_method.png"
)

plt.close()

print("\nAnalysis Completed")
print("Charts Saved Successfully")