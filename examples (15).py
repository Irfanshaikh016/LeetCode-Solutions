"""Topic: Exploratory Data Analysis
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

sales = pd.DataFrame({
    "Region": ["West", "East", "West", "North", "East", "North"],
    "Product": ["A", "B", "B", "A", "A", "B"],
    "Revenue": [1200, 900, 1500, 800, 1100, 1300],
    "Units": [3, 2, 4, 2, 3, 5]
})

# Example 1: Quick dataset health check
print("Example 1 — shape, types, missing values:")
print(sales.shape)
print(sales.dtypes)
print(sales.isna().sum())
print(sales.describe(numeric_only=True))

# Example 2: Business summary
print("\nExample 2 — revenue by region:")
print(sales.groupby("Region")["Revenue"].agg(["sum", "mean", "count"]))
