# 📘 Data Pipeline Practical Assignment

### CSV • JSON • Parquet • Data Cleaning • REST API • Logging

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Library-pandas-orange?style=for-the-badge&logo=pandas" />
  <img src="https://img.shields.io/badge/Tasks-4-success?style=for-the-badge" />
</p>

---

## 📌 1. Assignment Overview

This assignment focuses on building a **Data Cleaning Pipeline** using Python and pandas.

The main purpose is to understand how data is read from different file formats, cleaned, saved and collected from a web API.

All **4 tasks** are implemented in a single script, `pipeline.py`, using a reusable function called `run_pipeline()`.

## 🎯 2. Assignment Objectives

- Read CSV, JSON and Parquet files using pandas.
- Handle missing values written in different ways.
- Convert mixed date formats into a single date type.
- Remove empty and duplicate rows.
- Save cleaned data in Parquet format.
- Pull data from a public REST API and save it as JSON.
- Create a reusable function.
- Apply logging and error handling.

## 🛠️ 3. Tools & Technologies

| Technology      | Description                          |
| --------------- | ------------------------------------ |
| 🐍 Python 3.10+ | Programming language                 |
| 🐼 pandas       | Reading and cleaning data            |
| 🏹 PyArrow      | Reading and writing Parquet files    |
| 🌐 Requests     | Calling the REST API                 |
| 📝 logging      | Recording what the script does       |

## 🗄️ 4. Data Structure

**Input Folder:** `output/input/` (sample files created by the script)

| File               | Description                  | Rows |
| ------------------ | ---------------------------- | :--: |
| `orders.csv`       | Stores customer order details |  8   |
| `customers.json`   | Stores customer information   |  6   |
| `products.parquet` | Stores product details        |  5   |

### 🔄 Data Flow

- CSV, JSON, Parquet → Read → Clean → Save as Parquet
- REST API → Fetch → Save as JSON
- Both → Log file and summary report

## 📚 5. Concepts Implemented

### 01. File Reading

- `read_csv()`
- `read_json()`
- `read_parquet()`

### 02. Null Handling

- Blank, `-`, `NA`, `N/A`, `null`, `none` and `nan` become null
- Rows with every value null are removed
- Rows missing a required ID are removed
- Chosen columns are filled with `Unknown`

### 03. Date & Number Cleaning

- Accepted dates: `YYYY-MM-DD`, `DD/MM/YYYY`, `DD-Mon-YYYY`
- Unreadable dates and numbers become null
- Commas are removed from numbers, so `1,200` becomes `1200`

### 04. Duplicate Removal

- Text is trimmed and dates are standardised first
- Exact duplicate rows are then removed, keeping the first

### 05. REST API

- **Source:** `https://pypi.org/pypi/requests/json` (no key needed)
- **Timeout:** 15 seconds
- **Retries:** Up to 3 for connection problems and busy or failing servers

### 06. Logging & Error Handling

- **INFO:** Records each step.
- **WARNING:** Reports values that could not be converted.
- **ERROR:** Records a failed step with full details, then continues with the rest.

## 📝 6. Assignment Task List

| No. | Task Description                                       | Function        |
| :-: | ------------------------------------------------------ | --------------- |
| 01  | Read CSV, JSON and Parquet files with pandas           | `read_file()`   |
| 02  | Clean nulls, dates and duplicates, and save as Parquet | `clean()`, `save_parquet()` |
| 03  | Pull data from a public REST API and save the JSON     | `fetch_json()`, `save_json()` |
| 04  | Wrap it in a reusable function with logging and error handling | `run_pipeline()` |

<details>
<summary><b>📊 Cleaning Results</b></summary>

| File               | Rows Before | Rows After |
| ------------------ | :---------: | :--------: |
| `orders.csv`       |      8      |     5      |
| `customers.json`   |      6      |     4      |
| `products.parquet` |      5      |     3      |
| **Total**          |   **19**    |   **12**   |

</details>

## ⚙️ 7. How to Execute

Follow these steps to execute the assignment:

1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Install the libraries:
   ```bash
   pip install pandas pyarrow requests
   ```
4. Run the script:
   ```bash
   python pipeline.py
   ```
5. Check that the log ends with `Finished: success (0 error(s))`.
6. Open the `output/` folder to view the results.

## 📂 8. Assignment Files

| File                             | Description                          |
| -------------------------------- | ------------------------------------ |
| `README.md`                      | Assignment overview and instructions |
| `pipeline.py`                    | Complete Python code                 |
| `output/input/`                  | Sample input files                   |
| `output/*_clean.parquet`         | Three cleaned data files             |
| `output/api_data.json`           | Data pulled from the API             |
| `output/report.json`             | Row counts and errors                |
| `output/pipeline.log`            | Execution log                        |

## 🎓 9. Learning Outcomes

After completing this assignment, the following skills are developed:

- Working with CSV, JSON and Parquet formats.
- Cleaning missing, incorrect and duplicate data.
- Using pandas DataFrames.
- Consuming a REST API.
- Writing reusable functions.
- Adding logging and error handling to a program.

## 🏁 10. Conclusion

This assignment provides practical experience in building a data pipeline using Python.

By reading three file formats, cleaning the data, calling a REST API and wrapping the steps in a reusable function, the basic stages of data engineering are explored.

The assignment strengthens the understanding of how raw data can be turned into clean and reliable data for analysis.

---

<p align="center">
  <b>📘 Data Pipeline Practical Assignment</b><br/>
  <i>Learning Data Engineering Through Practical Implementation</i>
</p>
