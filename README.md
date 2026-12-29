
# Pandas-Practice

A structured, hands-on Pandas learning repository covering beginner to intermediate/advanced data analysis.

## Learning format

Each topic contains:
- `examples.py` — two practical examples with comments.
- `practice.py` — two exercises to solve independently.

There are 20 topics and 40 worked examples in total.

## Setup

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run an example

```bash
python 01_series_dataframe/examples.py
```

## Roadmap

| # | Topic | Folder |
|---:|---|---|
| 01 | Series and DataFrame | `01_series_dataframe` |
| 02 | Read and write CSV/Excel | `02_read_write_files` |
| 03 | Inspecting data | `03_data_inspection` |
| 04 | Selecting columns and rows | `04_selecting_data` |
| 05 | Filtering data | `05_filtering` |
| 06 | Sorting data | `06_sorting` |
| 07 | Missing values | `07_missing_values` |
| 08 | GroupBy and aggregation | `08_groupby_aggregation` |
| 09 | Value counts | `09_value_counts` |
| 10 | loc and iloc | `10_loc_iloc` |
| 11 | apply and lambda | `11_apply_lambda` |
| 12 | Merge | `12_merge` |
| 13 | Concat | `13_concat` |
| 14 | Removing duplicates | `14_duplicates` |
| 15 | Rename and data types | `15_rename_astype` |
| 16 | String operations | `16_string_operations` |
| 17 | Date/time operations | `17_datetime_operations` |
| 18 | Pivot tables | `18_pivot_tables` |
| 19 | Exporting data | `19_export_data` |
| 20 | Exploratory data analysis | `20_eda` |

## Suggested workflow

1. Read the topic notes and run both examples.
2. Predict the output before running the code.
3. Complete both practice questions without looking for solutions.
4. Add your own notes and commit your progress to GitHub.

## Notes

- Examples use small, readable datasets so you can understand each operation.
- File I/O examples create files in the current working directory.
- Some examples use `openpyxl` for Excel support.
- Pandas behavior can vary slightly by version; see the official documentation at https://pandas.pydata.org/docs/.
