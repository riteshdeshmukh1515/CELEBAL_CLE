
# 🚀 Week 8 – Delta Lake Fundamentals

### Delta Lake • ACID Transactions • MERGE INTO • Idempotency • Time Travel • RESTORE • OPTIMIZE • VACUUM

---

## 📌 Assignment Overview

This assignment focuses on understanding and implementing **Delta Lake** features using Apache Spark and Databricks.

Delta Lake provides a reliable storage layer for data lakes by supporting ACID transactions, data versioning, schema enforcement, and efficient data management.

The practical exercises use the NYC Taxi dataset to explore Delta table creation, transaction history, incremental data updates using MERGE operations, Time Travel, table restoration, file optimization, and storage cleanup.

The assignment demonstrates how Delta Lake helps maintain data consistency, recover from accidental changes, handle incremental updates, and improve storage efficiency in modern data engineering workflows.

The practical implementation is organized into two notebooks, supported by the original dataset, correction dataset, and screenshots of the completed exercises.

## 🎯 Assignment Objectives

- Understand Delta Lake architecture and its importance in data engineering.
- Create and manage Delta tables using Databricks.
- Explore Delta Lake transaction history.
- Understand ACID transactions and data versioning.
- Perform incremental data updates using MERGE INTO.
- Handle duplicate records during data ingestion.
- Implement idempotent data processing.
- Explore Delta Lake Time Travel functionality.
- Recover previous table versions using RESTORE.
- Optimize Delta tables using OPTIMIZE.
- Understand file cleanup using VACUUM.
- Analyze the impact of optimization on storage files.
- Maintain data consistency and reliability during data processing.

## 🛠️ Technologies & Tools

| Technology / Tool | Purpose |
|---|---|
| Python | Programming language |
| Apache Spark | Distributed data processing |
| PySpark | Python API for Spark |
| Databricks | Cloud-based data engineering platform |
| Delta Lake | Reliable storage layer for data lakes |
| Unity Catalog | Data organization and management |
| Spark SQL | SQL-based table operations |
| Delta Transaction Log | Maintains table versions and transaction history |
| Jupyter Notebook | Interactive development environment |
| CSV | Source and correction dataset format |
| Git & GitHub | Version control and assignment submission |

## 📂 Assignment Folder Structure

The assignment is organized into the following directory structure:

```text
Week_8_delta_lake/
│
├── data/
│   ├── taxi_trips.csv
│   └── trips_corrections.csv
│
├── notebooks/
│   ├── 00_load_dataset.ipynb
│   └── week8_delta_lake.ipynb
│
├── screenshots/
│   ├── Screenshot 2026-12-25 211735.png
│   ├── Screenshot 2026-12-25 211744.png
│   ├── Screenshot 2026-12-25 211758.png
│   ├── Screenshot 2026-12-25 211807.png
│   ├── Screenshot 2026-12-25 211821.png
│   ├── Screenshot 2026-12-25 211832.png
│   ├── Screenshot 2026-12-25 211841.png
│   ├── Screenshot 2026-12-25 211849.png
│   ├── Screenshot 2026-12-25 211902.png
│   ├── Screenshot 2026-12-25 211913.png
│   └── ... (remaining screenshots)
│
└── README.md
```

### 📁 Folder Description

| Folder / File | Description |
|---|---|
| data/ | Contains the original taxi dataset and correction dataset. |
| taxi_trips.csv | Original NYC Taxi trip dataset. |
| trips_corrections.csv | Contains correction records used for incremental update exercises. |
| notebooks/ | Contains Databricks notebooks. |
| 00_load_dataset.ipynb | Loads the original taxi dataset into Databricks. |
| week8_delta_lake.ipynb | Implements Delta Lake operations and practical exercises. |
| screenshots/ | Stores screenshots of practical implementation and execution results. |
| README.md | Complete assignment documentation. |

## 📊 Dataset Information

The assignment uses the NYC Taxi dataset.

Two CSV datasets are included:

### 1. taxi_trips.csv

The original taxi trip dataset containing information about pickup and drop-off timestamps, trip distances, fare amounts, and ZIP codes.

### 2. trips_corrections.csv

The correction dataset used to simulate real-world data updates.

It contains corrected fare amounts, new trip records, and a duplicate record for practicing data quality handling.

### Dataset Details

| Attribute | Description |
|---|---|
| Dataset Name | NYC Taxi Dataset |
| Original File | taxi_trips.csv |
| Correction File | trips_corrections.csv |
| File Format | CSV |
| Initial Records | 20,000 |
| Processing Tool | PySpark |
| Execution Platform | Databricks |

### Dataset Columns

| Column Name | Description |
|---|---|
| tpep_pickup_datetime | Taxi pickup date and time |
| tpep_dropoff_datetime | Taxi drop-off date and time |
| trip_distance | Total distance travelled |
| fare_amount | Taxi fare amount |
| pickup_zip | Pickup location ZIP code |
| dropoff_zip | Drop-off location ZIP code |
| trip_id | Unique identifier added for Delta Lake operations |

**Note:** The original dataset does not contain a unique trip identifier. A trip_id is generated during the initial Delta table creation to support record matching and MERGE operations.

## 🏗️ Databricks Unity Catalog Structure

The assignment uses Unity Catalog to organize and manage Delta tables.

### Catalog Structure

```text
workspace
    │
    └── taxi_training
          │
          ├── landing (Volume)
          │      │
          │      └── trips_corrections_generated.csv
          │
          ├── taxi_trips_delta (Delta Table)
          │
          └── taxi_small_files (Delta Table)
```

### Unity Catalog Objects

| Object | Name | Description |
|---|---|---|
| Catalog | workspace | Top-level data container |
| Schema | taxi_training | Stores assignment data objects |
| Volume | landing | Stores correction CSV files |
| Delta Table | taxi_trips_delta | Main Delta table for transaction and versioning exercises |
| Delta Table | taxi_small_files | Separate table for optimization and cleanup exercises |

**Schema:** workspace.taxi_training

**Main Delta Table:** workspace.taxi_training.taxi_trips_delta

**Optimization Table:** workspace.taxi_training.taxi_small_files

**Volume Location:** /Volumes/workspace/taxi_training/landing/

## ⚙️ Practical Implementation

The assignment is divided into four major tasks.

### 📘 Notebook 1 – Dataset Loading

**File:** 00_load_dataset.ipynb

This notebook focuses on preparing the Databricks environment and loading the NYC Taxi dataset into a managed table.

**Activities Performed:**

1. Created the training schema in Unity Catalog.
2. Created a managed volume named landing.
3. Uploaded the original taxi dataset into the volume.
4. Defined the dataset schema.
5. Read the CSV file using PySpark.
6. Loaded the dataset into a managed table.
7. Validated the total number of records.

**Output:**

Successfully loaded 20,000 taxi trip records into the source table.

### 📗 Notebook 2 – Delta Lake Fundamentals

**File:** week8_delta_lake.ipynb

This notebook covers four practical tasks involving Delta Lake transaction management, incremental updates, data recovery, and storage optimization.

### Task 1 – Create a Delta Table and Explore History

**Objective:** Understand Delta table creation and transaction history.

The source dataset is converted into Delta format and stored as a managed table.

**Activities Performed:**

1. Created the training schema and landing volume if they did not already exist.
2. Read the existing taxi trips table from Unity Catalog.
3. Generated a unique trip_id for each record.
4. Converted the source DataFrame into Delta format.
5. Saved the data as a managed Delta table.
6. Verified the uniqueness of trip identifiers.
7. Inspected the Delta transaction history.
8. Explored table details and storage information.

**Delta Table Created:**

workspace.taxi_training.taxi_trips_delta

**Concepts Practiced:**

- Delta table creation.
- Managed table storage.
- Unique identifiers.
- Transaction history.
- Table metadata inspection.
- Delta Lake versioning.

**Result:**

Successfully created the Delta table containing 20,000 records.

The initial transaction was recorded as version 0.

### Task 2 – Incremental Data Updates Using MERGE INTO

**Objective:** Implement incremental data processing and upsert operations using Delta Lake MERGE.

A correction dataset is generated to simulate real-world data updates.

**Correction Dataset Details**

| Operation | Records | Description |
|---|---:|---|
| Updated Records | 100 | Existing trip fares increased by 2.0 |
| New Records | 10 | New taxi trip records inserted |
| Duplicate Record | 1 | One existing record intentionally duplicated |
| Total Correction Records | 111 | Total generated correction records |

**Activities Performed:**

1. Generated corrected fare records.
2. Created new trip records.
3. Introduced a duplicate record to simulate a data quality issue.
4. Saved the correction dataset as a CSV file in the landing volume.
5. Read the correction file into a Spark DataFrame.
6. Removed duplicate records using the trip identifier.
7. Validated required fields.
8. Registered the correction dataset as a temporary view.
9. Applied MERGE INTO to update existing records and insert new records.
10. Inspected transaction history and operation metrics.

**MERGE Operation Logic**

| Condition | Action |
|---|---|
| Matching trip ID with changed fare | Update existing record |
| New trip ID | Insert new record |
| Duplicate source trip ID | Remove duplicate before MERGE |
| Matching trip ID with unchanged fare | Avoid unnecessary update |

**MERGE Execution Results**

| Metric | Result |
|---|---:|
| Source Correction Records | 111 |
| Records Updated | 100 |
| Records Inserted | 10 |
| Records Deleted | 0 |
| Records Affected | 110 |
| Duplicate Source Records Removed | 1 |
| Final Main Table Records | 20,010 |

#### Idempotency Validation

The same correction file was processed again to verify idempotency.

Idempotency means that executing the same operation multiple times should not produce unintended additional changes.

The notebook validates this using a data fingerprint based on:

- Total row count.
- Total fare amount.
- Content hash.

**Result:**

The second MERGE operation affected zero records.

Re-running the same correction file did not change the table data.

This demonstrates successful idempotent processing.

### Task 3 – Delta Lake Time Travel and RESTORE

**Objective:** Understand how Delta Lake maintains previous table versions and recovers data after accidental modifications.

This exercise intentionally introduces incorrect changes to the Delta table to demonstrate data recovery.

**Activities Performed:**

1. Identified and saved the latest valid table version.
2. Captured the original table fingerprint.
3. Performed an incorrect fare update.
4. Executed an accidental deletion operation.
5. Compared the modified table with the original state.
6. Accessed the previous table version using Time Travel.
7. Verified historical data using its fingerprint.
8. Restored the table to the previously saved valid version.
9. Validated the restored data.
10. Inspected transaction history after restoration.

#### Time Travel

Time Travel allows users to access previous versions of a Delta table.

It is useful for:

- Recovering historical data.
- Comparing different table versions.
- Investigating incorrect updates.
- Auditing data modifications.
- Verifying previous data states.

#### RESTORE

RESTORE is used to return a Delta table to a previous valid version.

**Validation Results**

| Metric | Result |
|---|---:|
| Valid Table Version | 2 |
| Records Before Accidental Changes | 20,010 |
| Records After Accidental Changes | 10,286 |
| Fare Total Before Changes | 189,371.50 |
| Restoration Status | Successful |
| Data Fingerprint | Matched original state |

The notebook successfully accessed the historical table version and restored the table to version 2.

**Result:**

The restored table matched the previously captured valid fingerprint, confirming successful data recovery.

### Task 4 – OPTIMIZE and VACUUM

**Objective:** Understand Delta Lake file optimization and storage cleanup.

A separate Delta table named taxi_small_files is created to demonstrate the impact of multiple small file writes.

#### A. Small File Creation

**Activities Performed:**

1. Created a separate Delta table.
2. Disabled automatic optimization settings for the exercise.
3. Divided the source records into multiple groups.
4. Performed 20 separate append operations.
5. Created multiple small data files.
6. Inspected table details before optimization.

**Before OPTIMIZE:**

- Number of files: 20
- Storage size: 349,759 bytes

#### B. OPTIMIZE Operation

OPTIMIZE improves Delta table storage efficiency by combining smaller files into fewer, larger files.

**Activities Performed:**

- Executed the OPTIMIZE operation.
- Inspected the updated table details.
- Compared the number of files before and after optimization.
- Verified that the underlying data remained unchanged.

**After OPTIMIZE:**

- Number of files: 1
- Storage size: 270,149 bytes

**Optimization Results**

| Metric | Before | After |
|---|---:|---:|
| Number of Files | 20 | 1 |
| Storage Size | 349,759 bytes | 270,149 bytes |
| Data Consistency | Original | Preserved |

The optimization reduced the number of files from 20 to 1 without changing the logical dataset.

#### C. VACUUM Operation

VACUUM is used to remove unreferenced data files that are older than the configured retention period.

**Activities Performed:**

1. Executed VACUUM in DRY RUN mode.
2. Identified files eligible for deletion.
3. Executed the actual VACUUM operation.
4. Inspected table details after cleanup.
5. Reviewed the transaction history.

**VACUUM Results**

| Metric | Result |
|---|---|
| Default Retention Period | 7 days |
| Files Eligible for Deletion | 0 |
| VACUUM Dry Run | Completed |
| VACUUM Operation | Executed |
| Final File Count | 1 |
| Final Storage Size | 270,149 bytes |

**Important Note:**

VACUUM does not immediately remove every old file. Files must satisfy the configured retention period before deletion.

The assignment uses the default seven-day safety retention period. Therefore, no files were eligible for deletion during the current execution.

The notebook explains that VACUUM can be run again after the retention period to demonstrate removal of eligible old files.

## 💻 Important Delta Lake Concepts Practiced

| Concept / Operation | Purpose |
|---|---|
| Delta Table | Stores data with transactional reliability |
| ACID Transactions | Maintains reliable and consistent data operations |
| DESCRIBE HISTORY | Displays transaction history |
| DESCRIBE DETAIL | Displays table metadata and storage details |
| MERGE INTO | Updates existing records and inserts new records |
| Deduplication | Removes duplicate source records |
| Idempotency | Ensures repeated processing does not create unintended changes |
| Time Travel | Accesses previous table versions |
| VERSION AS OF | Reads data from a specific version |
| RESTORE | Recovers a table to a previous version |
| OPTIMIZE | Combines small files to improve storage efficiency |
| VACUUM | Removes eligible unreferenced data files |
| DRY RUN | Identifies files that would be removed without deleting them |
| Transaction Log | Maintains Delta table changes and version history |

## 📈 Validation & Results

The assignment includes several validation activities to verify the correctness and reliability of Delta Lake operations.

| Task | Validation | Result |
|---|---|---|
| Task 1 | Delta table creation | Successfully created |
| Task 1 | Initial records | 20,000 |
| Task 1 | Unique trip identifiers | Validated |
| Task 1 | Transaction history | Version 0 recorded |
| Task 2 | Correction dataset | 111 records generated |
| Task 2 | Duplicate removal | 1 duplicate removed |
| Task 2 | Existing record updates | 100 records |
| Task 2 | New record insertion | 10 records |
| Task 2 | Final table count | 20,010 records |
| Task 2 | Idempotency | Verified |
| Task 3 | Historical version access | Verified |
| Task 3 | Table restoration | Successfully restored to version 2 |
| Task 3 | Data fingerprint | Matched original valid state |
| Task 4 | Small file creation | 20 files |
| Task 4 | OPTIMIZE | Reduced to 1 file |
| Task 4 | Data consistency | Preserved |
| Task 4 | VACUUM DRY RUN | 0 eligible files |

## 📸 Screenshots & Practical Evidence

The screenshots folder contains visual evidence of the assignment implementation and execution results.

The screenshots document the following practical activities:

1. Databricks schema and volume creation.
2. Initial Delta table creation.
3. Delta transaction history.
4. Generated correction dataset.
5. MERGE INTO execution results.
6. Updated and inserted record validation.
7. Duplicate record handling.
8. Idempotency verification.
9. Accidental data modification.
10. Time Travel using a previous table version.
11. Successful RESTORE operation.
12. Small file creation before optimization.
13. OPTIMIZE execution results.
14. File count comparison before and after optimization.
15. VACUUM DRY RUN results.
16. Final VACUUM execution and table history.

## 🎓 Learning Outcomes

By completing this assignment, I gained practical understanding of:

- Delta Lake architecture and its role in modern data engineering.
- Creating and managing Delta tables in Databricks.
- Understanding ACID transactions.
- Inspecting Delta table history and metadata.
- Implementing incremental data updates using MERGE.
- Handling duplicate records during data ingestion.
- Understanding idempotent data processing.
- Accessing historical table versions using Time Travel.
- Recovering incorrect data changes using RESTORE.
- Managing small files through OPTIMIZE.
- Understanding storage cleanup through VACUUM.
- Preserving data integrity during table operations.
- Improving data reliability and storage efficiency.

## ✅ Conclusion

The Week 8 Delta Lake assignment provided hands-on experience with important Delta Lake capabilities using Apache Spark and Databricks.

The practical exercises covered Delta table creation, transaction history, incremental data updates, duplicate handling, idempotency, Time Travel, and table restoration.

The assignment also demonstrated how OPTIMIZE improves file organization and how VACUUM manages unreferenced storage files.

Through these exercises, I learned how Delta Lake maintains data consistency, supports historical data recovery, handles incremental updates, and improves storage efficiency.

Overall, this assignment strengthened my understanding of transactional data lakes, data recovery, incremental processing, and storage optimization. These concepts are essential for building reliable, scalable, and production-ready data engineering pipelines.

---

### 🚀 Week 8 | Data Engineering Learning Assignments

**Technologies:** Python | PySpark | Apache Spark | Databricks | Delta Lake | Unity Catalog | Spark SQL
