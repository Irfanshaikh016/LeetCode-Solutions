"""Topic: String operations
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

df = pd.DataFrame({"Name": [" rahul ", "AMIT", "Priya Shaikh"]})

# Example 1: Strip whitespace and standardize capitalization
df["CleanName"] = df["Name"].str.strip().str.title()
print("Example 1:")
print(df)

# Example 2: Search strings without case sensitivity
df["Has_rah"] = df["Name"].str.contains("rah", case=False, na=False)
print("\nExample 2:")
print(df[["Name", "Has_rah"]])
