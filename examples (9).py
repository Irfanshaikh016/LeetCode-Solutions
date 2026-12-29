"""Topic: Merge DataFrames
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

students = pd.DataFrame({"ID": [1, 2, 3], "Name": ["Rahul", "Amit", "Priya"]})
marks = pd.DataFrame({"ID": [1, 2, 4], "Marks": [85, 90, 75]})

# Example 1: Inner merge — only matching IDs
print("Example 1 — inner merge:")
print(pd.merge(students, marks, on="ID", how="inner"))

# Example 2: Left merge — keep every row from the left DataFrame
print("\nExample 2 — left merge:")
print(pd.merge(students, marks, on="ID", how="left"))
