"""Topic: Exporting data
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

df = pd.DataFrame({"Name": ["Rahul", "Amit"], "Marks": [85, 90]})

# Example 1: Export to CSV without the index
df.to_csv("clean_students.csv", index=False)
print("Example 1: Saved clean_students.csv")

# Example 2: Export to Excel without the index
df.to_excel("clean_students.xlsx", index=False)
print("Example 2: Saved clean_students.xlsx")
