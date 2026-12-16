# 🚀 Week 6 – Databricks Unity Catalog Assignment

### Unity Catalog • Catalogs • Schemas • Volumes • SQL Editor • Delta Lake

---

## 📌 Assignment Overview

This assignment focuses on understanding and implementing **Databricks Unity Catalog** for organizing, storing, accessing, and managing data.

The practical work covers creating catalogs, schemas, and managed volumes, uploading CSV files, querying files directly through Databricks SQL Editor, and creating Delta tables for data analysis.

The assignment uses three sample datasets: `trips.csv`, `zones.csv`, and `payment_types.csv`.

## 🎯 Objectives

- Create a catalog, schema, and managed volume using Unity Catalog.
- Upload CSV files into the created volume.
- List and verify uploaded files using SQL.
- Read and query CSV files directly from volume paths.
- Create Delta tables using CTAS statements.
- Perform SQL-based analysis on the created tables.
- Understand how Unity Catalog organizes and manages data assets.

## 🛠️ Technologies & Tools

| Technology | Usage |
|---|---|
| Databricks | Cloud data engineering platform |
| Unity Catalog | Data organization and governance |
| Databricks SQL Editor | Execute SQL queries |
| Delta Lake | Create and manage Delta tables |
| PySpark | Read and process datasets |
| SQL | Data querying and analysis |
| CSV | Source data format |
| DuckDB | Local validation of query logic |

## 🏗️ Unity Catalog Structure

The following catalog and schema hierarchy is used in this assignment:

```text
                    Unity Catalog
                          │
                          ▼
                   trips_catalog
                          │
             ┌────────────┴────────────┐
             ▼                         ▼
           raw                      curated
             │                         │
             ▼                         ▼
          landing                  Delta Tables
          (Volume)                 ├── trips
             │                     ├── zones
             ▼                     └── payment_types
        Uploaded CSV Files
             │
       ┌─────┼──────────┐
       ▼     ▼          ▼
     trips  zones   payment_types
```

### 📂 Unity Catalog Objects

| Object | Name | Description |
|---|---|---|
| Catalog | `trips_catalog` | Top-level data container |
| Schema | `raw` | Stores the landing volume |
| Volume | `landing` | Stores uploaded CSV files |
| Schema | `curated` | Stores structured Delta tables |

**Volume Location:**

```text
/Volumes/trips_catalog/raw/landing/
```

## 📊 Assignment Datasets

Three CSV datasets are used for the practical exercises.

| Dataset | Description |
|---|---|
| `trips.csv` | Taxi trip details, fares, tips, and payments |
| `zones.csv` | Zone names, boroughs, and service zones |
| `payment_types.csv` | Payment type information |

The trips dataset contains 360 sample records.

## 📁 Assignment Folder Structure

```text
Week-6-Databricks-Unity-Catalog/
│
├── README.md
│
├── data/
│   ├── trips.csv
│   ├── zones.csv
│   └── payment_types.csv
│
├── sql/
│   ├── 01_create_catalog_schema_volume.sql
│   ├── 02_list_volume_files.sql
│   ├── 03_query_files_in_volume.sql
│   ├── 04_create_tables_from_volume.sql
│   ├── 05_analysis_queries.sql
│   └── 99_cleanup.sql
│
├── notebooks/
│   └── 01_setup_upload_and_query.py
│
├── scripts/
│   └── upload_with_cli.sh
│
├── docs/
│   └── upload_files_to_volume.md
│
└── validation/
    └── local_validation_output.txt
```

## ⚙️ Practical Implementation

### 01 — Create Catalog, Schema & Volume

Create the following Unity Catalog objects:

- Catalog: `trips_catalog`
- Schema: `raw`
- Managed Volume: `landing`
- Schema: `curated`

This establishes the storage and organization structure for the assignment.

**SQL Script:** `01_create_catalog_schema_volume.sql`

### 02 — Upload CSV Files

Upload the three datasets into the `landing` volume using Databricks Catalog Explorer.

Organize the files into separate folders:

```text
landing/
├── trips/trips.csv
├── zones/zones.csv
└── payment_types/payment_types.csv
```

### 03 — List Uploaded Files

Use the SQL `LIST` command to display the contents of the volume and verify that all datasets have been uploaded successfully.

**SQL Script:** `02_list_volume_files.sql`

### 04 — Query Files Directly in SQL Editor

Use Databricks SQL's `read_files()` function to read CSV files directly from the volume without creating tables first.

Important options:

- `format => 'csv'`
- `header => true`
- `inferColumnTypes => true`

**SQL Script:** `03_query_files_in_volume.sql`

### 05 — Create Delta Tables

Use `CREATE OR REPLACE TABLE AS SELECT` (CTAS) to convert the uploaded CSV datasets into structured Delta tables.

Tables created:

```text
trips_catalog.curated.trips
trips_catalog.curated.zones
trips_catalog.curated.payment_types
```

**SQL Script:** `04_create_tables_from_volume.sql`

### 06 — Perform SQL Analysis

Execute analytical queries on the created Delta tables.

The analysis includes:

- Total number of trips.
- Total fare, tips, and revenue.
- Trips grouped by payment type.
- Trips grouped by pickup zone.
- Joining trips with zone information.
- Monthly revenue analysis.

**SQL Script:** `05_analysis_queries.sql`

## 💻 SQL Concepts Practiced

| SQL Command / Function | Purpose |
|---|---|
| `CREATE CATALOG` | Create a catalog |
| `CREATE SCHEMA` | Create schemas |
| `CREATE VOLUME` | Create a managed volume |
| `LIST` | List files in a volume |
| `read_files()` | Read CSV files directly |
| `SELECT` | Retrieve records |
| `COUNT()` | Count records |
| `SUM()` | Calculate totals |
| `GROUP BY` | Group records |
| `ORDER BY` | Sort results |
| `JOIN` | Combine datasets |
| `CREATE TABLE AS SELECT` | Create Delta tables |
| `DROP` | Remove database objects |

## 📈 Validation & Results

The assignment includes a `validation/` directory containing the output of local DuckDB checks.

The checks cover:

- Dataset record counts.
- CSV data validation.
- Revenue calculations.
- Grouping and joining logic.
- Monthly revenue analysis.

**Validation note:** The SQL logic was checked locally using DuckDB. The Databricks-specific SQL statements, Unity Catalog volume operations, and notebook still need to be executed in a Databricks workspace for platform-level verification.

## 📸 Assignment Evidence

Capture the following screenshots after completing the practical:

1. Catalog created in Unity Catalog.
2. `raw` and `curated` schemas displayed.
3. `landing` volume created.
4. CSV files uploaded successfully.
5. Uploaded files displayed using `LIST`.
6. CSV data queried using `read_files()`.
7. Delta tables created in the `curated` schema.
8. SQL analysis query results.

## 🎓 Learning Outcomes

By completing this assignment, I gained practical understanding of:

- Databricks Unity Catalog architecture.
- Catalog, schema, and volume creation.
- File storage and management using Unity Catalog volumes.
- Uploading and accessing CSV datasets.
- Querying files directly through Databricks SQL Editor.
- Creating Delta tables using CTAS.
- Performing data analysis using SQL.
- Organizing raw and curated data layers.

## ✅ Conclusion

This Week 6 assignment provided hands-on experience with **Databricks Unity Catalog and Databricks SQL**. It demonstrated how catalogs, schemas, and volumes are used to organize data, how CSV files can be accessed directly from volumes, and how raw datasets can be converted into Delta tables for analytical queries.

Through these practical exercises, I strengthened my understanding of data organization, file management, SQL querying, and Delta Lake fundamentals in the Databricks environment.

---

**Week 6 | Data Engineering Learning Assignments**
