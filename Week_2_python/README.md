<div align="center">

# 🧹 Data Cleaning Pipeline

**Messy files in. Clean Parquet out.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.2+-150458?logo=pandas&logoColor=white)
![Parquet](https://img.shields.io/badge/Output-Parquet-50ABF1)

</div>

---

## ✨ Features

| | Feature | Details |
|---|---|---|
| 📥 | **Reads 3 formats** | CSV, JSON and Parquet |
| 🕳️ | **Handles nulls** | `N/A`, `null`, `none`, blanks and `-` become real nulls |
| 📅 | **Fixes dates** | Converts mixed formats to one date type |
| 👯 | **Removes duplicates** | Catches rows that differ only by spacing or date format |
| 🌐 | **Calls a REST API** | Timeout and automatic retries |
| 📝 | **Logs everything** | To the screen and to a log file |
| 🛡️ | **Fails safely** | One bad file does not stop the others |

## 🚀 Quick Start

```bash
pip install pandas pyarrow requests
python pipeline.py
```

The script creates its own sample data, so it runs straight away.
The API step needs an internet connection.

## 🔄 How It Works

```text
 CSV ─────┐
 JSON ────┼──▶ 📖 Read ──▶ 🧽 Clean ──▶ 💾 Parquet
 Parquet ─┘

 REST API ───▶ 🌐 Fetch ──────────────▶ 📄 JSON
```

## 📂 Project Structure

```text
Week-2_python/
├── pipeline.py                  # all the code
└── output/
    ├── input/                   # sample files
    ├── orders_clean.parquet
    ├── customers_clean.parquet
    ├── products_clean.parquet
    ├── api_data.json            # API response
    ├── report.json              # row counts and errors
    └── pipeline.log             # run history
```

## 📊 Sample Results

| File | Rows in | Rows out | Duplicates removed |
|---|:---:|:---:|:---:|
| `orders.csv` | 8 | 5 | 1 |
| `customers.json` | 6 | 4 | 1 |
| `products.parquet` | 5 | 3 | 1 |

Other removed rows were empty or had no ID.

### Before and after

**Before** (`orders.csv`)

```text
Order ID,Customer ID,Order Date,Amount,City
1002,C02,03/11/2026,"1,200", Pune
1002,C02,03/11/2026,"1,200", Pune
1003,C03,05-Nov-2026,N/A,Delhi
```

**After** (`orders_clean.parquet`)

| order_id | customer_id | order_date | amount | city |
|---|---|---|---|---|
| 1002 | C02 | 2026-11-03 | 1200.0 | Pune |
| 1003 | C03 | 2026-11-05 | *null* | Delhi |

## 🧩 Use Your Own Data

Edit the `DATASETS` list inside `main()`, and delete the `make_sample_data(inputs)` line:

```python
DATASETS = [
    {"path": "sales.csv",
     "date_columns": ["sale_date"],
     "numeric_columns": ["total"],
     "required_columns": ["sale_id"],
     "fill_values": {"region": "Unknown"}},
]
```

> 💡 Write column names in lowercase with underscores: `Sale Date` becomes `sale_date`.

To use another API, change `api_url` in `main()`.

## ⚠️ Good to Know

- Slash dates are read **day first**: `03/11/2026` is 3 November.
- Dates in other formats become null and are logged as warnings.
- Files are loaded fully into memory.
- Only one API response is fetched (no pagination).

---

<div align="center">

Built with 🐍 Python and 🐼 pandas

</div>
