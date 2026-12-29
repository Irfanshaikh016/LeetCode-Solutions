"""Topic: Rename columns and convert data types
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

df = pd.DataFrame({"student_name": ["Rahul", "Amit"], "marks": ["85", "90"]})

# Example 1: Rename columns
print("Example 1:")
renamed = df.rename(columns={"student_name": "Name", "marks": "Marks"})
print(renamed)

# Example 2: Convert Marks from string to integer
renamed["Marks"] = renamed["Marks"].astype(int)
print("\nExample 2 — dtypes:")
print(renamed.dtypes)
