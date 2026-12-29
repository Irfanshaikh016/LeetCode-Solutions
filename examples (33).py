"""Topic: Concat DataFrames
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd

first = pd.DataFrame({"Name": ["Rahul", "Amit"], "Marks": [85, 90]})
second = pd.DataFrame({"Name": ["Priya", "Neha"], "Marks": [78, 92]})

# Example 1: Stack rows
print("Example 1 — vertical:")
print(pd.concat([first, second], axis=0, ignore_index=True))

# Example 2: Place columns side by side; rows align by index
details = pd.DataFrame({"City": ["Pune", "Mumbai"]})
print("\nExample 2 — horizontal:")
print(pd.concat([first, details], axis=1))
