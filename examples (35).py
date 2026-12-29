"""Topic: Filtering data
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

# Example 1: One condition
print("Example 1 — marks above 85:")
print(students[students["Marks"] > 85])

# Example 2: Multiple conditions
print("\nExample 2 — AI students with marks at least 85:")
print(students[(students["Department"] == "AI") & (students["Marks"] >= 85)])
