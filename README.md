# E-Commerce Sales Analytics Using Python and Power BI

## Project Overview

This repository contains a complete workflow for cleaning, analyzing, and visualizing e-commerce sales data using Python. The project is designed to support business decision-making through data-driven insights about sales performance, customer behavior, profitability, and returns.

The repository includes:
- a raw dataset loader and cleaning pipeline
- multiple analysis scripts for sales, customers, profitability, returns, and business insights
- generated visualizations saved to the `visualization/` folder
- space for Power BI reports and dashboards in the `power bi/` folder

---

## Folder Structure

```text
.
├── analysis/
│   ├── business_insights.py
│   ├── customer_analysis.py
│   ├── profitable_analysis.py
│   ├── return_analysis.py
│   └── sales_analysis.py
├── cleaning/
│   └── data_cleaning.py
├── dataset/
│   ├── cleaned/
│   │   └── cleaned_ecommerce_sales.csv
│   └── raw/
│       └── ecommerce_sales_34500.csv
├── power bi/
├── reports/
└── visualization/
```

---

## Data Pipeline

### 1. Raw data ingestion
- Source file: `dataset/raw/ecommerce_sales_34500.csv`
- The raw file is loaded by `cleaning/data_cleaning.py`

### 2. Cleaning and feature generation
- Duplicate rows are removed
- Column names are standardized to lowercase `snake_case`
- Dates are parsed into `datetime`
- Text values are normalized
- Numeric columns are converted and invalid values are handled
- Missing values are filled or rows dropped as appropriate
- New features are created:
  - `age_group`
  - `year`
  - `month`
  - `quarter`
  - `day_name`

### 3. Cleaned dataset output
- Output file: `dataset/cleaned/cleaned_ecommerce_sales.csv`
- This cleaned dataset is the input for all analysis scripts

---

## Analysis Modules

### `analysis/sales_analysis.py`
Generates sales-focused KPIs and charts:
- total sales
- total orders
- total customers
- total quantity sold
- average order value
- sales by category
- sales by region
- sales by payment method
- top 10 products by sales
- monthly sales

Generates charts saved to `visualization/`:
- `category_sales.png`
- `region_sales.png`
- `payment_method.png`

### `analysis/customer_analysis.py`
Analyzes customer segments and distribution:
- unique customer count
- gender distribution
- age group distribution
- sales by gender

Generates charts saved to `visualization/`:
- `customer_gender.png`
- `customer_age_group.png`

### `analysis/profitable_analysis.py`
Focuses on profitability and cost analysis:
- average profit percentage
- profit percentage by category
- shipping cost by region
- average discount by category

Generates charts saved to `visualization/`:
- `profit_by_category.png`
- `shipping_cost_by_region.png`
- `discount_by_category.png`

### `analysis/return_analysis.py`
Analyzes returned orders:
- return summary counts
- returns by category

Generates chart saved to `visualization/`:
- `returns.png`

### `analysis/business_insights.py`
Summarizes high-level business insights:
- top sales category
- top revenue-generating region
- most used payment method
- highest spending age group
- average delivery days
- average profit percentage

---

## Dataset Schema

The cleaned dataset includes the following fields:

- `order_id` - unique order identifier
- `customer_id` - unique customer identifier
- `product_id` - unique product identifier
- `category` - product category
- `price` - unit price
- `discount` - discount applied
- `quantity` - quantity ordered
- `payment_method` - payment type used
- `order_date` - order date
- `delivery_days` - delivery duration in days
- `region` - customer region
- `returned` - whether order was returned
- `sales` - total sales amount after discount
- `shipping_cost` - shipping fee
- `profit_percentage` - profit margin percentage
- `customer_age` - age of customer
- `customer_gender` - customer gender
- `age_group` - derived age group category
- `year` - derived order year
- `month` - derived order month name
- `quarter` - derived order quarter
- `day_name` - derived order day name

---

## Project Flow Diagram

```mermaid
flowchart TD
    A[Raw Dataset] --> B[cleaning/data_cleaning.py]
    B --> C[Cleaned Dataset]
    C --> D[sales_analysis.py]
    C --> E[customer_analysis.py]
    C --> F[profitable_analysis.py]
    C --> G[return_analysis.py]
    C --> H[business_insights.py]
    D --> I[visualization/ charts]
    E --> I
    F --> I
    G --> I
    H --> J[Console insights]
```

---

## How to Run

1. Install Python dependencies if needed:
   - `pandas`
   - `matplotlib`
   - `seaborn`

2. Run data cleaning first:
   ```bash
   python cleaning/data_cleaning.py
   ```

3. Run each analysis script as needed:
   ```bash
   python analysis/sales_analysis.py
   python analysis/customer_analysis.py
   python analysis/profitable_analysis.py
   python analysis/return_analysis.py
   python analysis/business_insights.py
   ```

4. Open generated image files from `visualization/` to review charts.

---

## Notes

- This documentation does not change any project code.
- The `power bi/` and `reports/` folders are reserved for dashboard and reporting artifacts.
- Charts are created automatically by analysis scripts and saved to `visualization/`.

---

## Recommended Enhancements

- Add a `requirements.txt` file with pinned package versions.
- Add a project-specific Jupyter notebook for exploratory analysis.
- Create a Power BI dashboard using the cleaned dataset.
- Add data validation reporting in the cleaning pipeline.
