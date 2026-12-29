# Pandas Complete Learning Notes
> A beginner-friendly reference for the most-used Pandas concepts, with examples. Install first:
pip install pandas numpy openpyxl
import pandas as pd
import numpy as np
1. Series
A Series is a one-dimensional labelled data structure.
s = pd.Series([10, 20, 30])
print(s)

marks = pd.Series([85, 90, 78], index=["Amit", "Riya", "John"])
print(marks)
2. DataFrame
A DataFrame is a two-dimensional table with rows and columns.
data = {"Name": ["Amit", "Riya", "John"], "Marks": [85, 90, 78]}
df = pd.DataFrame(data)
print(df)
3. Read and write files
df = pd.read_csv("students.csv")       # Read CSV
df = pd.read_excel("students.xlsx")   # Read Excel
df.to_csv("output.csv", index=False)  # Save CSV
df.to_excel("output.xlsx", index=False)  # Save Excel
index=False prevents Pandas from writing the DataFrame row index as an
extra column.
4. Inspect data
print(df.head())       # First 5 rows
print(df.tail(3))      # Last 3 rows
print(df.shape)        # (rows, columns)
print(df.columns)      # Column names
print(df.dtypes)       # Data types
print(df.info())       # Structure and non-null counts
print(df.describe())   # Numeric summary
print(df.isnull().sum())  # Missing values per column
5. Select columns and rows
print(df["Name"])              # One column (Series)
print(df[["Name", "Marks"]])   # Multiple columns (DataFrame)
print(df.loc[0, "Name"])       # Label-based selection
print(df.iloc[0, 1])           # Position-based selection
print(df.iloc[0:3, 0:2])       # First 3 rows, first 2 columns
loc selects by labels; iloc selects by integer positions.
6. Filter rows
print(df[df["Marks"] > 80])
print(df[(df["Marks"] > 80) & (df["Age"] >= 18)])
print(df[df["Name"].isin(["Amit", "Riya"])])
print(df[df["Name"].str.contains("ri", case=False, na=False)])
Use & for AND and | for OR. Put each condition in parentheses.
7. Sort data
print(df.sort_values(by="Marks"))  # Ascending
print(df.sort_values(by="Marks", ascending=False))
print(df.sort_values(by=["Department", "Marks"], ascending=[True, False]))
8. Missing values
print(df.isnull())
print(df.isnull().sum())
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["City"] = df["City"].fillna("Unknown")
df = df.dropna()  # Remove rows containing missing values
Choose fillna or dropna based on the meaning of the data; do not
fill values blindly.
9. GroupBy and aggregation
GroupBy splits rows into groups so you can calculate summaries.
print(df.groupby("Department")["Marks"].mean())
print(df.groupby("Department")["Marks"].sum())
print(df.groupby("Department")["Marks"].agg(["mean", "max", "min", "count"]))
print(df.groupby("Department").size())  # Rows in each group
Common aggregation functions: mean, sum, count, min, max,
median.
10. value_counts
Counts how often each distinct value appears.
print(df["Department"].value_counts())
print(df["Department"].value_counts(normalize=True))  # Proportions
print(df["Department"].value_counts(dropna=False))
11. apply and lambda
apply runs a function on values. lambda creates a small anonymous
function.
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
df["Marks_Doubled"] = df["Marks"].apply(lambda x: x * 2)
For simple column calculations, vectorized Pandas operations are often
faster than apply.
12. Merge DataFrames
Merge combines tables using a common key, similar to a database join.
students = pd.DataFrame({"ID": [1, 2], "Name": ["Amit", "Riya"]})
scores = pd.DataFrame({"ID": [1, 2], "Marks": [85, 90]})

result = pd.merge(students, scores, on="ID", how="inner")
print(result)
Common how values: inner, left, right, outer.
13. Concatenate DataFrames
concat stacks DataFrames vertically or places them side by side.
combined_rows = pd.concat([df1, df2], axis=0, ignore_index=True)
combined_columns = pd.concat([df1, df2], axis=1)
axis=0 adds rows; axis=1 adds columns and aligns by index.
14. Find and remove duplicates
print(df.duplicated())
print(df.duplicated().sum())
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["Email"])
15. Rename columns and change data types
df = df.rename(columns={"Marks": "Score"})
df["Age"] = df["Age"].astype("int64")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
errors="coerce" converts invalid numeric values to missing values
(NaN).
16. String operations
Use .str to work with text columns.
df["Name"] = df["Name"].str.strip()
df["Name_Upper"] = df["Name"].str.upper()
df["Name_Lower"] = df["Name"].str.lower()
df["Email_Domain"] = df["Email"].str.split("@").str[-1]
df["Name"] = df["Name"].str.replace("旧", "new", regex=False)
17. Date and time operations
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Weekday"] = df["Date"].dt.day_name()
18. Pivot tables
Pivot tables summarize data by categories.
summary = pd.pivot_table(
    df,
    values="Sales",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)
print(summary)
19. Export CSV and Excel
df.to_csv("products.csv", index=False)
csv_data = pd.read_csv("products.csv")
print(csv_data)

df.to_excel("products.xlsx", index=False)
excel_data = pd.read_excel("products.xlsx")
print(excel_data)
For Excel support, install openpyxl.
20. Basic Exploratory Data Analysis (EDA)
EDA means examining a dataset to understand its structure, quality,
patterns, and unusual values.
print(df.shape)
print(df.head())
print(df.info())
print(df.describe(include="all"))
print(df.isnull().sum())
print(df.nunique())
print(df["Category"].value_counts())
print(df.corr(numeric_only=True))
Mini end-to-end practice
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
Recommended learning order
1. Series and DataFrame
2. Read/write files and inspection
3. Selecting, filtering, and sorting
4. Missing values and duplicates
5. GroupBy, aggregation, and value_counts
6. loc, iloc, apply, and lambda
7. Merge and concat
8. Data types, strings, and dates
9. Pivot tables and EDA
10. Export and complete mini-projects
Practice rule: Read a concept, close the notes, write the code
yourself, and then test it with a different dataset. Watching or copying
code alone is not enough.
