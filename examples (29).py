"""Topic: Date/time operations
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

df = pd.DataFrame({"Date": ["2026-01-15", "2026-02-20", "2026-03-05"]})
df["Date"] = pd.to_datetime(df["Date"])

# Example 1: Extract date components
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
print("Example 1:")
print(df)

# Example 2: Filter using a date condition
print("\nExample 2 — dates from February onward:")
print(df[df["Date"] >= "2026-02-01"])
