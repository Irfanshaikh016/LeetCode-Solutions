"""Topic: Selecting columns and rows
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

students = pd.DataFrame({
    "Name": ["Rahul", "Amit", "Priya", "Neha", "Raj", "Sneha"],
    "Department": ["AI", "CS", "AI", "CS", "AI", "CS"],
    "Age": [20, 21, 19, 22, 20, 21],
    "Marks": [85, 90, 78, 92, 88, 80]
})

# Example 1: Select one column and multiple columns
print("Example 1 — one column:")
print(students["Name"])
print("\nMultiple columns:")
print(students[["Name", "Marks"]])

# Example 2: Select a row slice
print("\nExample 2 — first three rows:")
print(students[:3])
