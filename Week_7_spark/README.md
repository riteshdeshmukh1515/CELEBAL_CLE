
# 🚀 Week 7 – Spark Fundamentals with PySpark

### Apache Spark • PySpark • DataFrames • Data Transformation • Joins • Window Functions • Spark SQL • Query Optimization

---

## 📌 Assignment Overview

This assignment focuses on understanding the fundamentals of **Apache Spark and PySpark** through practical implementation using the NYC Taxi dataset in Databricks.

The assignment covers loading and processing large datasets using Spark DataFrames, performing data exploration, applying transformations, executing aggregations, implementing different types of joins, and analyzing data using window functions.

It also introduces Spark SQL and query execution plans to understand how Spark processes data internally and how techniques such as broadcast joins can improve query performance.

The practical implementation is organized into two Jupyter notebooks, supported by a CSV dataset and execution screenshots.

## 🎯 Assignment Objectives

- Understand Apache Spark architecture and PySpark fundamentals.
- Load CSV datasets into Databricks using Spark.
- Create schemas, volumes, and tables using Unity Catalog.
- Read data into Spark DataFrames with an explicit schema.
- Perform data exploration and profiling.
- Apply filtering, selection, renaming, and column transformations.
- Perform grouping and aggregation operations.
- Create a ZIP-to-Borough dimension using PySpark.
- Implement different types of joins.
- Apply window functions for ranking and top-N analysis.
- Execute analytical queries using Spark SQL.
- Understand query execution plans and shuffle operations.
- Explore broadcast joins and their performance benefits.

## 🛠️ Technologies & Tools

| Technology / Tool | Purpose |
|---|---|
| Python | Programming language |
| Apache Spark | Distributed data processing |
| PySpark | Python API for Apache Spark |
| Databricks | Cloud-based data engineering platform |
| Unity Catalog | Data organization and management |
| Spark DataFrames | Structured data processing |
| Spark SQL | SQL-based data analysis |
| Delta Lake | Managed table storage |
| Jupyter Notebook | Interactive development environment |
| CSV | Source dataset format |
| Git & GitHub | Version control and assignment submission |

## 📂 Project Folder Structure

The assignment is organized into the following directory structure:

```text
Week_7_spark/
│
├── data/
│   └── taxi_trips.csv
│
├── notebooks/
│   ├── 00_load_dataset.ipynb
│   └── week7_spark_fundamentals.ipynb
│
├── screenshots/
│   ├── Screenshot 2026-12-25 152321.png
│   ├── Screenshot 2026-12-25 152330.png
│   ├── Screenshot 2026-12-25 152550.png
│   ├── Screenshot 2026-12-25 152631.png
│   ├── Screenshot 2026-12-25 152658.png
│   ├── Screenshot 2026-12-25 152718.png
│   ├── Screenshot 2026-12-25 162637.png
│   ├── Screenshot 2026-12-25 162700.png
│   ├── Screenshot 2026-12-25 162711.png
│   └── ...
│
└── README.md
```

### 📁 Folder Description

| Folder / File | Description |
|---|---|
| `data/` | Contains the NYC Taxi CSV dataset. |
| `notebooks/` | Contains both Databricks notebooks. |
| `screenshots/` | Stores screenshots of practical implementation and execution results. |
| `00_load_dataset.ipynb` | Creates the schema and volume, loads the CSV dataset, and creates the source table. |
| `week7_spark_fundamentals.ipynb` | Implements Spark DataFrame operations, joins, window functions, Spark SQL, and query optimization exercises. |
| `README.md` | Complete assignment documentation. |

## 📊 Dataset Information

The assignment uses the NYC Taxi dataset named:

`taxi_trips.csv`

The dataset contains taxi trip information, including pickup and drop-off timestamps, trip distances, fare amounts, and ZIP codes.

### Dataset Columns

| Column Name | Data Type | Description |
|---|---|---|
| `tpep_pickup_datetime` | Timestamp | Taxi pickup date and time |
| `tpep_dropoff_datetime` | Timestamp | Taxi drop-off date and time |
| `trip_distance` | Double | Total distance travelled |
| `fare_amount` | Double | Taxi fare amount |
| `pickup_zip` | Integer | Pickup location ZIP code |
| `dropoff_zip` | Integer | Drop-off location ZIP code |

**Dataset Size:** 20,000 records

## 🏗️ Databricks Unity Catalog Structure

The assignment uses Unity Catalog to organize the source dataset.

```text
workspace
    │
    └── taxi_training
          │
          ├── landing (Volume)
          │      │
          │      └── taxi_trips.csv
          │
          └── trips_raw (Table)
```

### Unity Catalog Objects

| Object | Name | Description |
|---|---|---|
| Catalog | `workspace` | Top-level data container |
| Schema | `taxi_training` | Stores training data objects |
| Volume | `landing` | Stores the uploaded CSV dataset |
| Table | `trips_raw` | Stores the loaded taxi trip records |

**Volume Path:**

```text
/Volumes/workspace/taxi_training/landing/
```

**Table Name:**

```text
workspace.taxi_training.trips_raw
```

## ⚙️ Practical Implementation

The assignment is divided into two main notebooks.

### 📘 Notebook 1: Dataset Loading

**File:** `00_load_dataset.ipynb`

This notebook focuses on preparing the Databricks environment and loading the NYC Taxi dataset into a managed table.

#### Step 1 – Create Schema and Volume

Create the training schema and managed volume using Spark SQL.

```python
spark.sql("""
    CREATE SCHEMA IF NOT EXISTS workspace.taxi_training
""")

spark.sql("""
    CREATE VOLUME IF NOT EXISTS workspace.taxi_training.landing
""")
```

#### Step 2 – Upload the Dataset

Upload `taxi_trips.csv` through Databricks Catalog Explorer.

Navigate to:

```text
workspace > taxi_training > landing
```

#### Step 3 – Define the Schema

Define the data types explicitly before reading the CSV file.

```python
schema = """
    tpep_pickup_datetime timestamp,
    tpep_dropoff_datetime timestamp,
    trip_distance double,
    fare_amount double,
    pickup_zip int,
    dropoff_zip int
"""
```

#### Step 4 – Read the CSV Dataset

Use the Spark CSV reader to load the dataset.

```python
df = (
    spark.read
    .option("header", True)
    .option("timestampFormat", "yyyy-MM-dd HH:mm:ss")
    .schema(schema)
    .csv("/Volumes/workspace/taxi_training/landing/taxi_trips.csv")
)
```

#### Step 5 – Save as a Managed Table

Store the loaded dataset in Unity Catalog.

```python
df.write.mode("overwrite").saveAsTable(
    "workspace.taxi_training.trips_raw"
)
```

#### Step 6 – Validate the Dataset

Verify that the table contains exactly 20,000 records.

```python
assert spark.table(
    "workspace.taxi_training.trips_raw"
).count() == 20000

print("Loaded 20,000 rows successfully")
```

**Result:** Successfully loaded 20,000 records into the `trips_raw` table.

---

### 📗 Notebook 2: Spark Fundamentals

**File:** `week7_spark_fundamentals.ipynb`

This notebook covers practical Spark DataFrame operations, data transformations, joins, window functions, Spark SQL, and query execution analysis.

#### Task 1 – Read Data into a Spark DataFrame

Read the source table into a Spark DataFrame.

```python
trips = spark.table(SOURCE)

trips.printSchema()

print("Rows:", trips.count())
print("Columns:", len(trips.columns))

display(trips.limit(5))
```

Activities performed:

- Read the table using `spark.table()`.
- Inspect the DataFrame schema.
- Count rows and columns.
- Display the first five records.

**Result:** 20,000 rows and 6 columns.

#### Task 2 – Data Profiling

Perform basic data profiling before applying transformations.

```python
display(
    trips.summary("count", "min", "max", "mean")
)
```

Check null values in every column.

```python
display(
    trips.select([
        F.sum(
            F.col(c).isNull().cast("int")
        ).alias(c + "_nulls")
        for c in trips.columns
    ])
)
```

Activities performed:

- Calculate record counts.
- Identify minimum and maximum values.
- Calculate average values.
- Check missing values in each column.

#### Task 3 – Create ZIP-to-Borough Dimension

Build a small ZIP-prefix-to-borough mapping using PySpark.

The dimension identifies approximate NYC boroughs using three-digit ZIP prefixes.

| ZIP Prefix | Borough |
|---|---|
| 100, 101, 102 | Manhattan |
| 103 | Staten Island |
| 104 | Bronx |
| 112 | Brooklyn |
| 110, 111, 113, 114, 116 | Queens |
| Other prefixes | Outside NYC |

PySpark functions used:

- `union()`
- `distinct()`
- `lpad()`
- `substring()`
- `when()`
- `otherwise()`

**Note:** ZIP-prefix mapping is an approximation for learning purposes. It does not represent exact official borough boundaries.

#### Task 4 – Ten PySpark DataFrame Exercises

The notebook implements ten practical exercises covering DataFrame operations.

| Exercise | Topic | Description |
|---|---|---|
| 1 | Select and Rename | Select required columns and rename pickup timestamp. |
| 2 | Filtering | Filter trips with distance greater than 5 miles and fare greater than 20. |
| 3 | Derived Columns | Calculate trip duration and fare per mile. |
| 4 | GroupBy & Aggregation | Calculate trip counts and average fare by pickup hour. |
| 5 | Aggregate Filtering | Group trips by pickup ZIP and filter groups based on trip count. |
| 6 | Inner Join | Join taxi trips with the ZIP-to-borough dimension. |
| 7 | Borough Analysis | Calculate trip counts and average distance by borough. |
| 8 | Left Anti Join | Identify drop-off ZIP codes that never appear as pickup ZIP codes. |
| 9 | Multiple Joins | Join pickup and drop-off borough information and analyze borough pairs. |
| 10 | Spark SQL | Create a temporary view and perform daily trip and revenue analysis. |

#### Task 5 – Data Transformation

Create additional columns to enrich the taxi trip dataset.

**Duration in Minutes:**

Calculate the difference between pickup and drop-off timestamps.

**Fare per Mile:**

Calculate the fare amount divided by trip distance.

The notebook uses:

- `withColumn()`
- `unix_timestamp()`
- `round()`
- `when()`

A conditional expression prevents division by zero.

#### Task 6 – Window Functions

Apply Spark window functions to perform ranking and analytical operations.

**Top 3 Fares per Borough**

Partition records by borough and order them by fare amount in descending order.

Use `row_number()` to identify the top three fare records in each borough.

**Ranking Functions Practiced:**

| Function | Purpose |
|---|---|
| `row_number()` | Assigns a unique sequential number to each row. |
| `rank()` | Assigns the same rank to tied values and leaves gaps after ties. |
| `dense_rank()` | Assigns the same rank to tied values without leaving gaps. |

The notebook also compares the three ranking functions using Manhattan trip records.

#### Task 7 – Spark SQL Analysis

Create a temporary view from the taxi trips DataFrame.

```python
trips.createOrReplaceTempView("v_trips")
```

Use Spark SQL to perform daily analytical operations.

Analysis includes:

- Daily trip count.
- Daily fare revenue.
- Top 10 dates based on revenue.

This demonstrates how SQL and PySpark DataFrames can work together in Apache Spark.

#### Task 8 – Query Execution Plan Analysis

Understand how Spark executes join operations internally.

Use:

```python
explain(mode="formatted")
```

Two join strategies are examined.

**1. Sort-Merge Join**

Use a merge hint to inspect the sort-merge join execution plan.

Observe shuffle operations such as:

- `Exchange`
- `hashpartitioning`
- `PhotonShuffleExchange`

**2. Broadcast Join**

Use Spark's broadcast function:

```python
F.broadcast(zips)
```

Broadcast joins distribute a small lookup DataFrame to the worker nodes, potentially reducing the need to shuffle the larger DataFrame.

Compare the execution plans to understand the differences between the two join strategies.

## 💻 Important PySpark Functions Practiced

| Function | Purpose |
|---|---|
| `spark.table()` | Read an existing table |
| `printSchema()` | Display DataFrame schema |
| `show()` | Display records |
| `display()` | Visualize DataFrame output |
| `count()` | Count records |
| `summary()` | Generate descriptive statistics |
| `select()` | Select columns |
| `alias()` | Rename columns |
| `filter()` | Filter records |
| `withColumn()` | Create or modify columns |
| `when()` | Apply conditional expressions |
| `groupBy()` | Group records |
| `agg()` | Perform aggregations |
| `union()` | Combine DataFrames |
| `distinct()` | Remove duplicate records |
| `join()` | Join multiple DataFrames |
| `left_anti` | Find unmatched records |
| `Window.partitionBy()` | Define window partitions |
| `row_number()` | Generate sequential row numbers |
| `rank()` | Rank records with gaps after ties |
| `dense_rank()` | Rank records without gaps after ties |
| `createOrReplaceTempView()` | Create temporary SQL views |
| `spark.sql()` | Execute Spark SQL |
| `explain()` | Inspect execution plans |
| `broadcast()` | Broadcast small DataFrames |

## ▶️ How to Run the Assignment

Follow these steps to execute the assignment in Databricks.

1. Open your Databricks workspace.
2. Import `00_load_dataset.ipynb` from the notebooks folder.
3. Attach compatible Databricks compute.
4. Run the first cell to create the schema and volume.
5. Upload `taxi_trips.csv` into the landing volume using Catalog Explorer.
6. Execute the remaining cells to load the dataset.
7. Verify that 20,000 records are loaded successfully.
8. Import `week7_spark_fundamentals.ipynb`.
9. Attach Serverless compute as specified in the notebook.
10. Set the source widget to `workspace.taxi_training.trips_raw`.
11. Click **Run All**.
12. Review the DataFrame outputs, analytical results, and execution plans.

## 📈 Validation & Results

The assignment includes several validation activities.

| Validation | Expected / Observed Result |
|---|---|
| Dataset loading | 20,000 records loaded |
| DataFrame schema | 6 columns |
| First records | Successfully displayed |
| Summary statistics | Count, minimum, maximum, and mean calculated |
| Null profiling | 0 null values in all 6 columns in the recorded output |
| Filtering | Long and expensive trips identified |
| Data transformation | Duration and fare-per-mile columns generated |
| Aggregation | Trip count and average fare calculated by hour |
| ZIP mapping | Approximate borough dimension created |
| Window functions | Ranking and top-three fare analysis |
| Spark SQL | Daily trip and revenue analysis |
| Query optimization | Sort-merge and broadcast execution plans inspected |

The dataset loading notebook includes an assertion to verify the 20,000-row count.

## 📸 Screenshots & Practical Evidence

The `screenshots/` folder contains visual evidence of the assignment implementation.

The screenshots document the practical execution and output of the following activities:

1. Databricks schema and volume creation.
2. Dataset upload and loading.
3. Successful 20,000-row validation.
4. Spark DataFrame schema and records.
5. Data profiling and null-value checks.
6. ZIP-to-borough dimension creation.
7. PySpark DataFrame transformations.
8. Filtering and aggregation results.
9. Join operations and borough analysis.
10. Window functions and ranking results.
11. Spark SQL query outputs.
12. Sort-merge and broadcast join execution plans.

## 🎓 Learning Outcomes

By completing this assignment, I gained practical knowledge of:

- Apache Spark fundamentals and distributed data processing.
- Working with PySpark DataFrames.
- Loading CSV datasets using explicit schemas.
- Organizing data using Databricks Unity Catalog.
- Data exploration, profiling, and validation.
- Applying DataFrame transformations and conditional expressions.
- Performing aggregations and analytical operations.
- Implementing different types of joins.
- Building lookup dimensions using PySpark.
- Applying window functions and ranking techniques.
- Combining Spark SQL with DataFrame operations.
- Understanding Spark execution plans and shuffle operations.
- Learning broadcast join strategies for query optimization.

## ✅ Conclusion

The Week 7 Spark Fundamentals assignment provided hands-on experience with **Apache Spark and PySpark** using the NYC Taxi dataset.

Starting with dataset loading and DataFrame exploration, the assignment covered essential data engineering operations such as filtering, transformation, aggregation, joins, and window functions.

It also provided practical exposure to Spark SQL, execution-plan analysis, shuffle operations, and broadcast joins.

Overall, this assignment strengthened my understanding of distributed data processing and provided a foundation for working with larger datasets and advanced data engineering workflows using Apache Spark and Databricks.

---

### 🚀 Week 7 | Data Engineering Learning Assignments

**Technologies:** Python | PySpark | Apache Spark | Databricks | Unity Catalog | Spark SQL
