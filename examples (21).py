"""Topic: Pivot tables
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

sales = pd.DataFrame({
    "City": ["Pune", "Pune", "Mumbai", "Mumbai", "Pune"],
    "Product": ["Laptop", "Phone", "Laptop", "Phone", "Phone"],
    "Revenue": [50000, 20000, 55000, 22000, 18000]
})

# Example 1: Sum revenue by city and product
print("Example 1:")
print(pd.pivot_table(sales, values="Revenue", index="City", columns="Product", aggfunc="sum"))

# Example 2: Average revenue by city
print("\nExample 2:")
print(pd.pivot_table(sales, values="Revenue", index="City", aggfunc="mean"))
