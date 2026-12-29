"""Topic: GroupBy and aggregation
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

# Example 1: Average marks by department
print("Example 1:")
print(students.groupby("Department")["Marks"].mean())

# Example 2: Several aggregations in one operation
print("\nExample 2:")
summary = students.groupby("Department")["Marks"].agg(["sum", "mean", "min", "max", "count"])
print(summary)
