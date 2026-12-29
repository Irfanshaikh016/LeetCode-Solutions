"""Topic: Read and write CSV/Excel
Run this file with: python examples.py
Each file contains two worked examples.
"""
import pandas as pd
from pathlib import Path

# Example 1: Create a CSV, then read it
data = pd.DataFrame({"Name": ["Rahul", "Amit"], "Marks": [85, 90]})
data.to_csv("students.csv", index=False)
loaded = pd.read_csv("students.csv")
print("Example 1 — Read CSV:")
print(loaded)

# Example 2: Create and read an Excel file
data.to_excel("students.xlsx", index=False)
loaded_excel = pd.read_excel("students.xlsx")
print("\nExample 2 — Read Excel:")
print(loaded_excel)
