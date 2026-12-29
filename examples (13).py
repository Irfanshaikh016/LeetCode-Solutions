"""Topic: Removing duplicates
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

df = pd.DataFrame({
    "Name": ["Rahul", "Amit", "Rahul", "Priya"],
    "City": ["Pune", "Mumbai", "Pune", "Delhi"],
    "Marks": [85, 90, 85, 78]
})

# Example 1: Detect duplicate rows
print("Example 1:")
print(df.duplicated())

# Example 2: Remove duplicate rows
print("\nExample 2:")
print(df.drop_duplicates())
