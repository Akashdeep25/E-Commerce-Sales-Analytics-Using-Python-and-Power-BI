import pandas as pd

df = pd.read_csv("dataset/cleaned/cleaned_ecommerce_sales.csv")

print("="*60)
print("BUSINESS INSIGHTS")
print("="*60)

# Highest Sales Category
top_category = (
    df.groupby("category")["sales"]
      .sum()
      .idxmax()
)

top_category_sales = (
    df.groupby("category")["sales"]
      .sum()
      .max()
)

print(f"\nTop Category: {top_category}")
print(f"Sales: {top_category_sales:,.2f}")

# Top Region
top_region = (
    df.groupby("region")["sales"]
      .sum()
      .idxmax()
)

print(f"\nTop Region: {top_region}")

# Most Used Payment Method
top_payment = (
    df["payment_method"]
      .value_counts()
      .idxmax()
)

print(f"\nMost Used Payment Method: {top_payment}")

# Highest Spending Age Group
top_age = (
    df.groupby("age_group")["sales"]
      .sum()
      .idxmax()
)

print(f"\nHighest Spending Age Group: {top_age}")

# Average Delivery Days
avg_delivery = df["delivery_days"].mean()

print(f"\nAverage Delivery Days: {avg_delivery:.2f}")

# Average Profit Percentage
avg_profit = df["profit_percentage"].mean()

print(f"\nAverage Profit Percentage: {avg_profit:.2f}%")