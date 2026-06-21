import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("dataset/cleaned/cleaned_ecommerce_sales.csv")

print("=" * 50)
print("RETURN ANALYSIS")
print("=" * 50)

returns = df["returned"].value_counts()

print("\nReturn Summary")
print(returns)

return_category = (
    df.groupby("category")["returned"]
    .count()
)

print("\nReturns by Category")
print(return_category)

os.makedirs("visualization", exist_ok=True)

plt.figure(figsize=(7,7))
returns.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Returned Orders")
plt.tight_layout()
plt.savefig("visualization/returns.png")
plt.close()

print("\nReturn Analysis Complete")