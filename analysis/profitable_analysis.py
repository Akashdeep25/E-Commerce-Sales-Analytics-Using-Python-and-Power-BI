import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# LOAD CLEANED DATA
# ==========================================

df = pd.read_csv(
    "dataset/cleaned/cleaned_ecommerce_sales.csv"
)

print("=" * 60)
print("PROFITABILITY ANALYSIS")
print("=" * 60)

# ==========================================
# AVERAGE PROFIT
# ==========================================

avg_profit = df["profit_percentage"].mean()

print("\nAverage Profit Percentage:")
print(round(avg_profit, 2))

# ==========================================
# PROFIT BY CATEGORY
# ==========================================

category_profit = (
    df.groupby("category")["profit_percentage"]
      .mean()
      .sort_values(ascending=False)
)

print("\nProfit Percentage By Category:")
print(category_profit)

# ==========================================
# SHIPPING COST BY REGION
# ==========================================

shipping_cost = (
    df.groupby("region")["shipping_cost"]
      .sum()
      .sort_values(ascending=False)
)

print("\nShipping Cost By Region:")
print(shipping_cost)

# ==========================================
# DISCOUNT BY CATEGORY
# ==========================================

discount_analysis = (
    df.groupby("category")["discount"]
      .mean()
      .sort_values(ascending=False)
)

print("\nAverage Discount By Category:")
print(discount_analysis)

# ==========================================
# CREATE VISUALIZATION FOLDER
# ==========================================

os.makedirs(
    "visualization",
    exist_ok=True
)

# ==========================================
# PROFIT BY CATEGORY CHART
# ==========================================

plt.figure(figsize=(12, 6))

bars = plt.bar(
    category_profit.index,
    category_profit.values
)

# PROFIT / LOSS LINE
plt.axhline(
    y=0,
    color="red",
    linestyle="--",
    linewidth=2,
    label="Profit/Loss Boundary"
)

plt.title(
    "Profit Percentage by Category"
)

plt.xlabel("Category")
plt.ylabel("Profit Percentage (%)")

plt.xticks(rotation=45)

# VALUE LABELS
for bar in bars:

    value = bar.get_height()

    if value >= 0:
        plt.text(
            bar.get_x() + bar.get_width()/2,
            value + 1,
            f"{value:.1f}%",
            ha="center"
        )
    else:
        plt.text(
            bar.get_x() + bar.get_width()/2,
            value - 3,
            f"{value:.1f}%",
            ha="center"
        )

plt.legend()

plt.tight_layout()

plt.savefig(
    "visualization/profit_by_category.png"
)

plt.close()

# ==========================================
# SHIPPING COST BY REGION
# ==========================================

plt.figure(figsize=(12, 6))

bars = plt.bar(
    shipping_cost.index,
    shipping_cost.values
)

plt.title(
    "Shipping Cost by Region"
)

plt.xlabel("Region")
plt.ylabel("Shipping Cost")

plt.xticks(rotation=45)

for bar in bars:

    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        value,
        f"{value:.0f}",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "visualization/shipping_cost_by_region.png"
)

plt.close()

# ==========================================
# DISCOUNT BY CATEGORY
# ==========================================

plt.figure(figsize=(12, 6))

bars = plt.bar(
    discount_analysis.index,
    discount_analysis.values
)

plt.title(
    "Average Discount by Category"
)

plt.xlabel("Category")
plt.ylabel("Average Discount (%)")

plt.xticks(rotation=45)

for bar in bars:

    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        value,
        f"{value:.1f}",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "visualization/discount_by_category.png"
)

plt.close()

# ==========================================
# TOP PROFITABLE CATEGORY
# ==========================================

top_category = category_profit.idxmax()
top_profit = category_profit.max()

print("\nMost Profitable Category:")
print(top_category)

print("\nProfit Percentage:")
print(round(top_profit, 2))

# ==========================================
# LOSS MAKING CATEGORY
# ==========================================

loss_categories = category_profit[
    category_profit < 0
]

if len(loss_categories) > 0:

    print("\nLoss Making Categories:")

    print(loss_categories)

else:

    print("\nNo Loss Making Categories Found")

# ==========================================
# COMPLETE
# ==========================================

print("\n" + "=" * 60)
print("PROFITABILITY ANALYSIS COMPLETED")
print("=" * 60)

print("\nCharts Generated:")

print("1. profit_by_category.png")
print("2. shipping_cost_by_region.png")
print("3. discount_by_category.png")