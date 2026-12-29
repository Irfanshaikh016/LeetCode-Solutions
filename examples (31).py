"""Topic: Series and DataFrame
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

# Example 1: Create a Series
marks = pd.Series([85, 90, 78], index=["Rahul", "Amit", "Priya"])
print("Example 1 — Series:")
print(marks)

# Example 2: Create a DataFrame from a dictionary
students = pd.DataFrame({
    "Name": ["Rahul", "Amit", "Priya"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 78]
})
print("\nExample 2 — DataFrame:")
print(students)
