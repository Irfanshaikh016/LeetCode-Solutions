"""Topic: loc and iloc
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

# Example 1: loc uses index labels and column names
print("Example 1:")
print(students.loc[0, "Name"])
print(students.loc[1:3, ["Name", "Marks"]])

# Example 2: iloc uses integer positions
print("\nExample 2:")
print(students.iloc[0, 2])
print(students.iloc[:3, [0, 3]])
