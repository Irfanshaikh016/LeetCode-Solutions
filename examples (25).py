"""Topic: Inspecting data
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

# Example 1: Inspect dimensions, column types, and non-null counts
print("Example 1 — shape:")
print(students.shape)
print("\nInfo:")
students.info()

# Example 2: Summary statistics and preview
print("\nExample 2 — describe:")
print(students.describe(numeric_only=True))
print("\nLast three rows:")
print(students.tail(3))
