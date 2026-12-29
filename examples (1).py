"""Topic: Value counts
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

# Example 1: Count values in a category
print("Example 1:")
print(students["Department"].value_counts())

# Example 2: Show proportions as percentages
print("\nExample 2 — percentage:")
print(students["Department"].value_counts(normalize=True).mul(100))
