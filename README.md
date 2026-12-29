# Pandas Complete Learning Notes

> A beginner-friendly reference for the most-used Pandas concepts, with practical examples.

---

## Setup & Installation

Install the required packages first:

```bash
pip install pandas numpy openpyxl
```

Import them in your Python script or notebook:

```python
import pandas as pd
import numpy as np
```

---

## Table of Contents

1. [Series](#1-series)
2. [DataFrame](#2-dataframe)
3. [Read and Write Files](#3-read-and-write-files)
4. [Inspect Data](#4-inspect-data)
5. [Select Columns and Rows](#5-select-columns-and-rows)
6. [Filter Rows](#6-filter-rows)
7. [Sort Data](#7-sort-data)
8. [Missing Values](#8-missing-values)
9. [GroupBy and Aggregation](#9-groupby-and-aggregation)
10. [value_counts](#10-value_counts)
11. [apply and lambda](#11-apply-and-lambda)
12. [Merge DataFrames](#12-merge-dataframes)
13. [Concatenate DataFrames](#13-concatenate-dataframes)
14. [Find and Remove Duplicates](#14-find-and-remove-duplicates)
15. [Rename Columns and Change Data Types](#15-rename-columns-and-change-data-types)
16. [String Operations](#16-string-operations)
17. [Date and Time Operations](#17-date-and-time-operations)
18. [Pivot Tables](#18-pivot-tables)
19. [Export CSV and Excel](#19-export-csv-and-excel)
20. [Basic Exploratory Data Analysis (EDA)](#20-basic-exploratory-data-analysis-eda)
- [Mini End-to-End Practice](#mini-end-to-end-practice)
- [Recommended Learning Order](#recommended-learning-order)

---

## 1. Series

A **Series** is a one-dimensional labelled data structure.

```python
s = pd.Series([10, 20, 30])
print(s)

marks = pd.Series([85, 90, 78], index=["Amit", "Riya", "John"])
print(marks)
```

---

## 2. DataFrame

A **DataFrame** is a two-dimensional table with rows and columns.

```python
data = {"Name": ["Amit", "Riya", "John"], "Marks": [85, 90, 78]}
df = pd.DataFrame(data)
print(df)
```

---

## 3. Read and Write Files

```python
df = pd.read_csv("students.csv")          # Read CSV
df = pd.read_excel("students.xlsx")      # Read Excel
df.to_csv("output.csv", index=False)     # Save CSV
df.to_excel("output.xlsx", index=False)  # Save Excel
```

> **Note:** `index=False` prevents Pandas from writing the DataFrame row index as an extra column.

---

## 4. Inspect Data

```python
print(df.head())          # First 5 rows
print(df.tail(3))         # Last 3 rows
print(df.shape)           # (rows, columns)
print(df.columns)         # Column names
print(df.dtypes)          # Data types
print(df.info())          # Structure and non-null counts
print(df.describe())      # Numeric summary
print(df.isnull().sum())  # Missing values per column
```

---

## 5. Select Columns and Rows

```python
print(df["Name"])              # One column (Series)
print(df[["Name", "Marks"]])   # Multiple columns (DataFrame)
print(df.loc[0, "Name"])       # Label-based selection
print(df.iloc[0, 1])           # Position-based selection
print(df.iloc[0:3, 0:2])       # First 3 rows, first 2 columns
```

> **Note:** `loc` selects by labels; `iloc` selects by integer positions.

---

## 6. Filter Rows

```python
print(df[df["Marks"] > 80])
print(df[(df["Marks"] > 80) & (df["Age"] >= 18)])
print(df[df["Name"].isin(["Amit", "Riya"])])
print(df[df["Name"].str.contains("ri", case=False, na=False)])
```

> **Tip:** Use `&` for **AND** and `|` for **OR**. Always put each condition in parentheses.

---

## 7. Sort Data

```python
print(df.sort_values(by="Marks"))  # Ascending
print(df.sort_values(by="Marks", ascending=False))
print(df.sort_values(by=["Department", "Marks"], ascending=[True, False]))
```

---

## 8. Missing Values

```python
print(df.isnull())
print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["City"] = df["City"].fillna("Unknown")
df = df.dropna()  # Remove rows containing missing values
```

> **Note:** Choose `fillna` or `dropna` based on the meaning of the data; do not fill values blindly.

---

## 9. GroupBy and Aggregation

`groupby` splits rows into groups so you can calculate summaries.

```python
print(df.groupby("Department")["Marks"].mean())
print(df.groupby("Department")["Marks"].sum())
print(df.groupby("Department")["Marks"].agg(["mean", "max", "min", "count"]))
print(df.groupby("Department").size())  # Rows in each group
```

Common aggregation functions: `mean`, `sum`, `count`, `min`, `max`, `median`.

---

## 10. `value_counts`

Counts how often each distinct value appears.

```python
print(df["Department"].value_counts())
print(df["Department"].value_counts(normalize=True))  # Proportions
print(df["Department"].value_counts(dropna=False))
```

---

## 11. `apply` and `lambda`

`apply` runs a function on values. `lambda` creates a small anonymous function.

```python
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
df["Marks_Doubled"] = df["Marks"].apply(lambda x: x * 2)
```

> **Tip:** For simple column calculations, vectorized Pandas operations (e.g., `df["Marks"] * 2`) are often faster than `apply`.

---

## 12. Merge DataFrames

`merge` combines tables using a common key, similar to a database join.

```python
students = pd.DataFrame({"ID": [1, 2], "Name": ["Amit", "Riya"]})
scores = pd.DataFrame({"ID": [1, 2], "Marks": [85, 90]})

result = pd.merge(students, scores, on="ID", how="inner")
print(result)
```

Common `how` values: `inner`, `left`, `right`, `outer`.

---

## 13. Concatenate DataFrames

`concat` stacks DataFrames vertically or places them side by side.

```python
combined_rows = pd.concat([df1, df2], axis=0, ignore_index=True)
combined_columns = pd.concat([df1, df2], axis=1)
```

> **Note:** `axis=0` adds rows; `axis=1` adds columns and aligns by index.

---

## 14. Find and Remove Duplicates

```python
print(df.duplicated())
print(df.duplicated().sum())

df = df.drop_duplicates()
df = df.drop_duplicates(subset=["Email"])
```

---

## 15. Rename Columns and Change Data Types

```python
df = df.rename(columns={"Marks": "Score"})
df["Age"] = df["Age"].astype("int64")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
```

> **Note:** `errors="coerce"` converts invalid numeric values to missing values (`NaN`).

---

## 16. String Operations

Use `.str` to work with text columns.

```python
df["Name"] = df["Name"].str.strip()
df["Name_Upper"] = df["Name"].str.upper()
df["Name_Lower"] = df["Name"].str.lower()
df["Email_Domain"] = df["Email"].str.split("@").str[-1]
df["Name"] = df["Name"].str.replace("old", "new", regex=False)
```

---

## 17. Date and Time Operations

```python
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Weekday"] = df["Date"].dt.day_name()
```

---

## 18. Pivot Tables

Pivot tables summarize data by categories.

```python
summary = pd.pivot_table(
    df,
    values="Sales",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)
print(summary)
```

---

## 19. Export CSV and Excel

```python
df.to_csv("products.csv", index=False)
csv_data = pd.read_csv("products.csv")
print(csv_data)

df.to_excel("products.xlsx", index=False)
excel_data = pd.read_excel("products.xlsx")
print(excel_data)
```

> **Note:** For Excel support, install `openpyxl`.

---

## 20. Basic Exploratory Data Analysis (EDA)

EDA means examining a dataset to understand its structure, quality, patterns, and unusual values.

```python
print(df.shape)
print(df.head())
print(df.info())
print(df.describe(include="all"))
print(df.isnull().sum())
print(df.nunique())
print(df["Category"].value_counts())
print(df.corr(numeric_only=True))
```

---

## Mini End-to-End Practice

```python
import pandas as pd
import numpy as np

data = {
    "Name": ["Amit", "Riya", "John", "Sara", "Amit"],
    "Department": ["IT", "HR", "IT", "Sales", "IT"],
    "Age": [21, 22, np.nan, 24, 21],
    "Marks": [85, 72, 90, 38, 85]
}

df = pd.DataFrame(data)

# Inspect
print(df.head())
print(df.info())

# Clean
df["Age"] = df["Age"].fillna(df["Age"].mean())
df = df.drop_duplicates()

# Analyse
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
print(df.groupby("Department")["Marks"].mean())
print(df["Result"].value_counts())

# Sort and export
df = df.sort_values("Marks", ascending=False)
df.to_csv("cleaned_students.csv", index=False)
```

---

## Recommended Learning Order

1. Series and DataFrame
2. Read/write files and inspection
3. Selecting, filtering, and sorting
4. Missing values and duplicates
5. GroupBy, aggregation, and `value_counts`
6. `loc`, `iloc`, `apply`, and `lambda`
7. Merge and concat
8. Data types, strings, and dates
9. Pivot tables and EDA
10. Export and complete mini-projects

> **Practice Rule:** Read a concept, close the notes, write the code yourself, and then test it with a different dataset. Watching or copying code alone is not enough.
