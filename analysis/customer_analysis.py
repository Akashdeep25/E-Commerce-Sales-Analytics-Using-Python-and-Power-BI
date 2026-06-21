import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("dataset/cleaned/cleaned_ecommerce_sales.csv")

print("=" * 50)
print("CUSTOMER ANALYSIS")
print("=" * 50)

# Total Customers
print("\nTotal Customers:")
print(df["customer_id"].nunique())

# Gender Distribution
gender = df["customer_gender"].value_counts()

print("\nGender Distribution")
print(gender)

# Age Group Distribution
age_group = df["age_group"].value_counts()

print("\nAge Group Distribution")
print(age_group)

# Sales by Gender
sales_gender = df.groupby("customer_gender")["sales"].sum()

print("\nSales by Gender")
print(sales_gender)

os.makedirs("visualization", exist_ok=True)

# Gender Chart
plt.figure(figsize=(6,5))
gender.plot(kind="bar")
plt.title("Customers by Gender")
plt.tight_layout()
plt.savefig("visualization/customer_gender.png")
plt.close()

# Age Group Chart
plt.figure(figsize=(8,5))
age_group.plot(kind="bar")
plt.title("Customers by Age Group")
plt.tight_layout()
plt.savefig("visualization/customer_age_group.png")
plt.close()

print("\nCustomer Analysis Complete")