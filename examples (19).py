"""Topic: Missing values
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Rahul", "Amit", "Priya", "Neha"],
    "Age": [20, np.nan, 19, 22],
    "Marks": [85, 90, np.nan, 92]
})

# Example 1: Detect and count missing values
print("Example 1 — missing-value mask:")
print(df.isna())
print("\nMissing count:")
print(df.isna().sum())

# Example 2: Fill missing values with column-specific values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(0)
print("\nExample 2 — filled data:")
print(df)
