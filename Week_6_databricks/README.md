# Databricks Unity Catalog: Catalog, Schema, Volume, Files and SQL Editor

## 1. Project Overview

This project demonstrates the practical implementation of **Databricks Unity Catalog** for organizing, managing, storing, and querying data using Databricks SQL and PySpark.

The assignment focuses on creating a catalog, schema, and managed volume; uploading CSV files into the volume; querying files directly from the volume using SQL; and creating Delta tables for further analysis.

Three sample datasets are used: taxi trips, zone information, and payment type details. These datasets demonstrate how raw files can be accessed and transformed into structured tables for analytical queries.

The project follows a simple data workflow:

**CSV Files → Unity Catalog Volume → SQL Queries → Delta Tables → Data Analysis**

## 2. Assignment Objectives

The main objectives of this assignment are:

1. Understand the Unity Catalog object hierarchy in Databricks.
2. Create a catalog, schema, and managed volume.
3. Understand how files are stored and accessed through Unity Catalog volumes.
4. Upload CSV datasets into the created volume.
5. List and verify uploaded files using SQL.
6. Query CSV files directly from the volume using `read_files()` and CSV file paths.
7. Create managed Delta tables from the uploaded CSV files using CTAS.
8. Perform SQL-based data analysis on the created Delta tables.
9. Understand how Unity Catalog helps organize and govern data assets.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Databricks | Cloud-based data engineering and analytics platform |
| Unity Catalog | Centralized data organization and governance |
| Databricks SQL Editor | Execute SQL queries |
| Delta Lake | Store structured data in Delta table format |
| PySpark | Read and process CSV files using Python |
| SQL | Query, transform, and analyze datasets |
| CSV | Source data format |
| DuckDB | Locally validate analytical query logic |

## 4. Unity Catalog Architecture

Unity Catalog provides a centralized way to organize and manage data assets in Databricks.

It follows a three-level namespace:

**Catalog → Schema → Table / Volume**

For this assignment, the following structure is created:

```text
trips_catalog
│
└── raw
    │
    └── landing (Volume)
        │
        ├── trips/
        │   └── trips.csv
        │
        ├── zones/
        │   └── zones.csv
        │
        └── payment_types/
            └── payment_types.csv

trips_catalog
│
└── curated
    │
    ├── trips
    ├── zones
    └── payment_types
```

### Unity Catalog Objects

**1. Catalog – `trips_catalog`**

A catalog is the top-level container in Unity Catalog. It organizes related schemas and their data assets.

**2. Schema – `raw`**

A schema is a logical container inside a catalog. The `raw` schema stores the landing volume used for the original uploaded datasets.

**3. Volume – `landing`**

A volume is a Unity Catalog object used to store and manage files such as CSV, JSON, and Parquet files.

The volume stores the original source datasets before they are converted into Delta tables.

**4. Schema – `curated`**

The `curated` schema contains structured Delta tables created from the uploaded CSV datasets. These tables are used for SQL analysis.

## 5. Dataset Description

The project uses three CSV datasets.

### 5.1 trips.csv

This dataset contains taxi trip information.

It includes details such as:

- Trip ID
- Pickup date
- Pickup zone
- Drop-off zone
- Payment type
- Passenger count
- Trip distance
- Fare amount
- Tip amount
- Total amount

The dataset contains **360 sample trip records**.

### 5.2 zones.csv

This dataset contains information about taxi service zones.

It includes:

- Zone ID
- Zone name
- Borough
- Service zone

This dataset helps identify the geographical details associated with taxi trips.

### 5.3 payment_types.csv

This dataset contains payment type information used in the trips dataset.

It helps organize and analyze transactions based on their payment methods.

## 6. Volume Storage Location

After creating the catalog, schema, and volume, the uploaded files are stored at the following Unity Catalog path:

```text
/Volumes/trips_catalog/raw/landing/
```

The individual dataset paths are:

```text
/Volumes/trips_catalog/raw/landing/trips/trips.csv

/Volumes/trips_catalog/raw/landing/zones/zones.csv

/Volumes/trips_catalog/raw/landing/payment_types/payment_types.csv
```

These paths allow Databricks SQL and PySpark to access the uploaded files directly.

## 7. Project Folder Structure

```text
Databricks-Unity-Catalog/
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

## 8. Implementation Steps

### Step 1: Create Catalog, Schema and Volume

The first step is to create the required Unity Catalog objects.

The following SQL operations are performed:

- Create the catalog named `trips_catalog`.
- Create the schema named `raw`.
- Create the managed volume named `landing`.
- Create the `curated` schema for storing processed Delta tables.

The volume acts as the landing location for all source CSV files.

SQL file: `01_create_catalog_schema_volume.sql`

### Step 2: Upload CSV Files to the Volume

After creating the volume, upload the three CSV datasets:

1. `trips.csv`
2. `zones.csv`
3. `payment_types.csv`

The files are organized into separate folders:

```text
landing/
│
├── trips/
│   └── trips.csv
│
├── zones/
│   └── zones.csv
│
└── payment_types/
    └── payment_types.csv
```

The upload can be performed through the Databricks Catalog Explorer interface or other supported upload methods.

### Step 3: List Files in the Volume

After uploading the datasets, verify that the files are available in the volume.

The SQL `LIST` command can be used to display the contents of a volume directory.

This step confirms that the source files have been uploaded to the correct location.

SQL file: `02_list_volume_files.sql`

### Step 4: Query CSV Files Directly Using SQL

Databricks supports querying CSV files directly without first creating permanent tables.

The `read_files()` function can read CSV files from Unity Catalog volume paths.

Important options include:

- `format => 'csv'`: Specifies the file format.
- `header => true`: Uses the first row as column names.
- `inferColumnTypes => true`: Automatically detects column data types.

This allows the source datasets to be inspected directly through the Databricks SQL Editor.

SQL file: `03_query_files_in_volume.sql`

### Step 5: Create Delta Tables

After validating the uploaded CSV files, create structured Delta tables using the SQL `CREATE OR REPLACE TABLE AS SELECT` (CTAS) operation.

The following tables are created:

| Catalog | Schema | Table |
|---|---|---|
| trips_catalog | curated | trips |
| trips_catalog | curated | zones |
| trips_catalog | curated | payment_types |

The tables are created using data read directly from the Unity Catalog volume.

Delta Lake provides reliable table storage and supports efficient querying and data management.

SQL file: `04_create_tables_from_volume.sql`

### Step 6: Perform Data Analysis

Once the Delta tables are created, SQL queries are used to analyze the datasets.

The analysis includes:

- Displaying trip records.
- Counting total trips.
- Calculating total fare amount.
- Calculating total tips and revenue.
- Analyzing trips by payment type.
- Analyzing trips by pickup zone.
- Joining trips with zone information.
- Analyzing monthly revenue.

These queries demonstrate how uploaded raw files can be converted into structured data for analytical reporting.

SQL file: `05_analysis_queries.sql`

## 9. SQL Concepts Covered

The assignment demonstrates the following SQL concepts:

| SQL Concept | Application |
|---|---|
| `CREATE CATALOG` | Create a catalog |
| `CREATE SCHEMA` | Create schemas |
| `CREATE VOLUME` | Create a managed volume |
| `LIST` | Display files inside a volume |
| `read_files()` | Read CSV files directly |
| `SELECT` | Retrieve dataset records |
| `COUNT()` | Count records |
| `SUM()` | Calculate totals |
| `GROUP BY` | Group records by categories |
| `ORDER BY` | Sort query results |
| `JOIN` | Combine related datasets |
| `CREATE TABLE AS SELECT` | Create Delta tables from source files |
| `DROP` | Remove project objects during cleanup |

## 10. Validation and Testing

The project includes a local validation folder containing the output of analytical query checks performed using DuckDB.

The local validation checks help verify the CSV data and analytical query logic before running the corresponding queries in Databricks.

The validation includes:

- Checking the number of trip records.
- Checking zone and payment type datasets.
- Calculating total fares, tips, and revenue.
- Validating grouping and joining logic.
- Checking monthly revenue analysis.

**Important:** Local DuckDB validation is not the same as executing the project in Databricks. The Databricks SQL scripts and notebook are provided for execution in a Databricks workspace. The Databricks-specific operations must be run and verified there.

## 11. Expected Results

Based on the supplied sample datasets and local validation:

| Validation | Expected Result |
|---|---:|
| Total trip records | 360 |
| Total fare amount | Depends on the supplied CSV data |
| Total tips | Depends on the supplied CSV data |
| Total revenue | Depends on the supplied CSV data |
| Zone records | Depends on the supplied CSV data |
| Payment type records | Depends on the supplied CSV data |

The exact financial totals should be confirmed using the provided CSV files and the SQL analysis queries.

## 12. Screenshots for Assignment Submission

The following screenshots can be captured from Databricks as evidence of implementation:

1. **Catalog Creation:** Catalog Explorer displaying `trips_catalog`.
2. **Schema Creation:** The `raw` and `curated` schemas.
3. **Volume Creation:** The `landing` volume under the `raw` schema.
4. **File Upload:** The three uploaded CSV files and their folders.
5. **Volume Listing:** SQL output showing the uploaded files.
6. **Direct File Query:** SQL Editor displaying results from `read_files()`.
7. **Delta Table Creation:** The created tables under the `curated` schema.
8. **Data Analysis:** SQL query results showing trip counts, revenue, and payment analysis.

## 13. Cleanup

The project includes `99_cleanup.sql` to remove the objects created during the assignment when they are no longer required.

**Warning:** Cleanup operations can permanently delete the project tables, volume files, schemas, and catalog. Execute this script only when you have finished the assignment and no longer need the data.

## 14. Learning Outcomes

After completing this assignment, the following concepts are understood:

- Unity Catalog's catalog, schema, and volume hierarchy.
- Creating and managing Unity Catalog objects.
- Storing files in managed volumes.
- Accessing uploaded files through volume paths.
- Querying CSV files directly using Databricks SQL.
- Creating Delta tables from raw datasets.
- Performing analytical SQL queries on Delta tables.
- Understanding the role of raw and curated schemas in data organization.
- Validating data-processing logic using a local SQL engine.

## 15. Conclusion

This assignment demonstrates how Databricks Unity Catalog can be used to organize and manage data assets through catalogs, schemas, and volumes.

The three CSV datasets are uploaded into a managed volume and queried directly using Databricks SQL. After validating the source data, Delta tables are created in the curated schema and used for further analysis.

Overall, the assignment provides practical experience with Unity Catalog, file management, Databricks SQL, Delta Lake, and basic data engineering workflows.
