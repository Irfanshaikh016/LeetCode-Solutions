"""Topic: apply and lambda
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

# Example 1: Add a result label based on marks
students["Result"] = students["Marks"].apply(
    lambda mark: "Pass" if mark >= 40 else "Fail"
)
print("Example 1:")
print(students[["Name", "Marks", "Result"]])

# Example 2: Transform a numeric column
students["BonusMarks"] = students["Marks"].apply(lambda mark: mark + 5)
print("\nExample 2:")
print(students[["Name", "Marks", "BonusMarks"]])
