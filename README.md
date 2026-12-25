
# 🚀 Celebal Learning Engagement (CLE)

<h3 align="center">Big Data Engineering | Enterprise Data Warehouse | Cloud Data Platforms</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Program-Celebal%20CLE-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Domain-Data%20Engineering-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Assignments-08-success?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge" />
</p>

<p align="center">
  <b>A Hands-on Learning Journey in Data Engineering, SQL, Python, Data Warehousing, Apache Spark and Azure Databricks.</b>
</p>

---

## 👨‍💻 About This Repository

**Name:** Ritesh Deshmukh  
**Domain:** Big Data & Enterprise Data Warehouse (EDW)  
**Organization:** Celebal Technologies  
**Program:** Celebal Learning Engagement (CLE)

### 📌 Overview

This repository documents my weekly technical assignments and hands-on learning activities completed as part of the **Celebal Learning Engagement (CLE)** program.

The learning journey focuses on developing practical skills in data engineering, database management, Python programming, software development practices, dimensional modelling, distributed data processing and cloud-based data platforms.

Across eight weeks, I worked on practical assignments involving:

- SQL analytics and relational database operations.
- Python-based data processing and API integration.
- Git and GitHub version control workflows.
- Python code refactoring, testing and quality practices.
- Star Schema implementation with SCD Type 2.
- Azure Databricks and Unity Catalog.
- Apache Spark and PySpark fundamentals.
- Delta Lake transactions, data recovery and optimization.

Each weekly folder contains the corresponding assignment implementation, notebooks, datasets, screenshots and supporting documentation.

---

## 📚 Weekly Assignments

| Week | Learning Area | Assignment |
|:---:|---|---|
| 01 | SQL | [📂 Explore Assignment](Week1_SQL/) |
| 02 | Python for Data Engineers | [📂 Explore Assignment](Week_2_python/) |
| 03 | Git & GitHub | [📂 Explore Assignment](Week_3_git/) |
| 04 | Code Refactoring & Testing | [📂 Explore Assignment](Week_4_refactor/) |
| 05 | Data Warehousing & Modelling | [📂 Explore Assignment](Week_5_Star_Schema/) |
| 06 | Azure Databricks & Unity Catalog | [📂 Explore Assignment](Week_6_databricks/) |
| 07 | Apache Spark & PySpark Fundamentals | [📂 Explore Assignment](Week_7_spark/) |
| 08 | Delta Lake Fundamentals | [📂 Explore Assignment](Week_8_delta_lake/) |

---

## 🗓️ Detailed Weekly Learning & Implementation

### 🔹 Week 01 — SQL Practical Assignment

**Focus:** SQL Queries and Data Analysis

- Database creation and data loading using MySQL.
- Writing SQL queries with SELECT, WHERE, ORDER BY and DISTINCT.
- Applying aggregate functions such as COUNT, SUM, AVG, MIN and MAX.
- Implementing INNER JOIN, LEFT JOIN and other SQL joins.
- Using GROUP BY and HAVING clauses.
- Writing queries using Common Table Expressions (CTEs).
- Implementing window functions such as RANK() and ROW_NUMBER().
- Calculating running totals.
- Solving Top-N per group analytical problems.

**Key Takeaway:** Developed a strong foundation in SQL querying, relational database operations and analytical data retrieval.

**Technology:** MySQL | SQL

[➡️ View Week 01 Assignment](Week1_SQL/)

---

### 🔹 Week 02 — Python for Data Engineers

**Focus:** Data Processing, Cleaning and API Integration

- Reading CSV, JSON and Parquet files using Pandas.
- Processing and transforming structured datasets.
- Handling missing values and null records.
- Cleaning date columns and removing duplicate records.
- Converting processed datasets into Parquet format.
- Fetching data from public REST APIs.
- Storing API responses in JSON format.
- Developing reusable Python functions.
- Implementing logging and exception handling.

**Key Takeaway:** Learned to build reusable data processing workflows and work with multiple data formats and external data sources.

**Technology:** Python | Pandas | REST API | JSON | Parquet

[➡️ View Week 02 Assignment](Week_2_python/)

---

### 🔹 Week 03 — Git & GitHub

**Focus:** Version Control and Collaborative Development

- Initializing and managing Git repositories.
- Tracking changes using Git.
- Creating meaningful commits.
- Working with branches.
- Pushing local code to GitHub.
- Creating and managing Pull Requests.
- Reviewing peer Pull Requests.
- Resolving merge conflicts.
- Managing `.gitignore`.
- Understanding collaborative development workflows.

**Key Takeaway:** Learned professional version control practices and collaborative software development using Git and GitHub.

**Technology:** Git | GitHub

[➡️ View Week 03 Assignment](Week_3_git/)

---

### 🔹 Week 04 — Python Code Refactoring & Testing

**Focus:** Modular Programming, Code Quality and Automated Testing

- Refactoring scripts into reusable Python modules.
- Implementing modular programming principles.
- Organizing code into packages.
- Managing configurations using environment variables and `.env`.
- Implementing logging and exception handling.
- Writing automated unit tests using Pytest.
- Using fixtures and parametrized tests.
- Mocking HTTP requests.
- Implementing code linting and formatting using Ruff.
- Adding type hints and project configuration.
- Working with `pyproject.toml`.
- Developing an installable Python package and CLI.

**Key Takeaway:** Learned to develop maintainable, reusable, testable and well-structured Python applications.

**Technology:** Python | Pytest | Ruff | dotenv | TOML

[➡️ View Week 04 Assignment](Week_4_refactor/)

---

### 🔹 Week 05 — Data Warehousing & Star Schema

**Focus:** Dimensional Modelling and SCD Type 2 Implementation

- Designing a Star Schema for a trips dataset.
- Creating a central fact table: `fact_trips`.
- Implementing dimension tables.
- Creating staging tables and loading source data.
- Establishing primary and foreign key relationships.
- Implementing Slowly Changing Dimension Type 2 (SCD Type 2) on the zone dimension.
- Maintaining historical records using effective dates.
- Managing current-record flags.
- Implementing surrogate key lookups.
- Performing analytical SQL queries.
- Validating data integrity and warehouse records.

**Key Takeaway:** Gained practical understanding of dimensional modelling, historical data tracking and relational data warehouse implementation.

**Technology:** MySQL 8 | SQL | Star Schema | SCD Type 2

[➡️ View Week 05 Assignment](Week_5_Star_Schema/)

---

### 🔹 Week 06 — Azure Databricks & Unity Catalog

**Focus:** Cloud Data Management and Databricks SQL Analytics

- Exploring the Azure Databricks workspace.
- Creating and managing Unity Catalog catalogs.
- Creating schemas and managed volumes.
- Uploading datasets into Unity Catalog volumes.
- Working with CSV datasets.
- Accessing uploaded files using Databricks SQL.
- Reading files directly through SQL queries.
- Creating Delta tables using CTAS.
- Performing data exploration and analytical queries.
- Working with trips-related datasets.
- Performing trip and payment analysis.
- Integrating GitHub repositories using Databricks Git folders.

**Key Takeaway:** Gained practical experience with cloud-based data management, Unity Catalog, Databricks SQL and Git integration.

**Technology:** Azure Databricks | Unity Catalog | SQL | Delta Lake | PySpark | GitHub

[➡️ View Week 06 Assignment](Week_6_databricks/)

---

### 🔹 Week 07 — Apache Spark & PySpark Fundamentals

**Focus:** Distributed Data Processing and Spark DataFrame Operations

This assignment focuses on understanding Apache Spark fundamentals and implementing data processing operations using PySpark with the NYC Taxi dataset.

**Practical Implementation:**

- Loading the NYC Taxi CSV dataset into Databricks.
- Creating schemas and volumes using Unity Catalog.
- Defining explicit schemas for Spark DataFrames.
- Reading and exploring datasets using PySpark.
- Performing data profiling and descriptive statistics.
- Checking missing values across dataset columns.
- Applying DataFrame selection, filtering and column transformations.
- Creating derived columns such as trip duration and fare per mile.
- Performing grouping and aggregation operations.
- Creating a ZIP-to-Borough dimension using ZIP prefixes as an approximate mapping.
- Implementing INNER JOIN and LEFT ANTI JOIN operations.
- Joining pickup and drop-off borough information.
- Performing borough-wise trip analysis.
- Implementing window functions such as ROW_NUMBER(), RANK() and DENSE_RANK().
- Identifying top three fare records per borough.
- Creating temporary views and performing Spark SQL analysis.
- Analyzing daily trip counts and revenue.
- Exploring query execution plans using formatted explain plans.
- Understanding Sort-Merge Join and Broadcast Join strategies.
- Learning about shuffle operations and Spark query optimization.

**Key Takeaway:** Developed practical understanding of distributed data processing, PySpark DataFrames, joins, window functions, Spark SQL and query optimization techniques.

**Technology:** Python | Apache Spark | PySpark | Databricks | Unity Catalog | Spark SQL | NYC Taxi Dataset

**Assignment Folder:** `Week_7_spark/`

[➡️ View Week 07 Assignment](Week_7_spark/)

---

### 🔹 Week 08 — Delta Lake Fundamentals

**Focus:** ACID Transactions, Incremental Data Processing, Time Travel and Storage Optimization

This assignment focuses on implementing Delta Lake features using Apache Spark and Databricks with the NYC Taxi dataset.

**Practical Implementation:**

**Task 1 – Delta Table Creation and History**

- Creating and managing Delta tables.
- Generating unique trip identifiers.
- Converting source datasets into Delta format.
- Exploring Delta table metadata.
- Inspecting transaction history.
- Understanding Delta Lake versioning and ACID transactions.

**Task 2 – Incremental Data Processing Using MERGE**

- Generating corrected taxi fare records.
- Creating new trip records.
- Introducing duplicate records for data quality testing.
- Removing duplicate source records.
- Implementing MERGE INTO for updates and inserts.
- Updating 100 existing records.
- Inserting 10 new records.
- Validating the final 20,010 records.
- Testing idempotency by processing the same correction dataset again.
- Verifying data consistency using fingerprints.

**Task 3 – Time Travel and RESTORE**

- Identifying valid Delta table versions.
- Capturing original table fingerprints.
- Performing intentional incorrect updates and deletions.
- Accessing historical table versions using Time Travel.
- Comparing historical and current data.
- Restoring the table to a previous valid version.
- Validating the restored dataset.

**Task 4 – OPTIMIZE and VACUUM**

- Creating a separate Delta table for small-file experiments.
- Performing multiple append operations.
- Generating 20 small data files.
- Applying OPTIMIZE to combine small files.
- Reducing the file count from 20 to 1.
- Comparing storage sizes before and after optimization.
- Exploring VACUUM and DRY RUN operations.
- Understanding the default seven-day retention period.
- Inspecting eligible files for deletion.

**Key Takeaway:** Gained practical understanding of Delta Lake transaction management, incremental data processing, idempotency, historical data recovery and storage optimization.

**Technology:** Python | PySpark | Apache Spark | Databricks | Delta Lake | Unity Catalog | Spark SQL

**Assignment Folder:** `Week_8_delta_lake/`

[➡️ View Week 08 Assignment](Week_8_delta_lake/)

---

## 🛠️ Technologies & Tools

| Category | Technologies |
|---|---|
| Programming Languages | Python, SQL |
| Relational Database | MySQL 8 |
| Data Processing | Pandas, PySpark |
| Data Formats | CSV, JSON, Parquet |
| API Integration | REST API, Requests |
| Version Control | Git, GitHub |
| Testing Framework | Pytest |
| Code Quality | Ruff |
| Python Configuration | dotenv, TOML |
| Data Warehousing | Star Schema, SCD Type 1, SCD Type 2 |
| Cloud Platform | Microsoft Azure |
| Data Engineering Platform | Azure Databricks |
| Data Governance | Unity Catalog |
| Distributed Processing | Apache Spark, PySpark |
| Storage & Analytics | Delta Lake, Databricks SQL |
| Data Management | ACID Transactions, MERGE, Time Travel |
| Optimization | OPTIMIZE, VACUUM, Broadcast Join |

---

## 🗂️ Repository Structure

```text
CELEBAL_CLE/
│
├── Week1_SQL/
│   └── SQL Practical Assignment
│
├── Week_2_python/
│   └── Python Data Processing
│
├── Week_3_git/
│   └── Git & GitHub Workflows
│
├── Week_4_refactor/
│   └── Python Refactoring & Testing
│
├── Week_5_Star_Schema/
│   └── Data Warehouse & Star Schema
│
├── Week_6_databricks/
│   ├── data/
│   ├── sql/
│   ├── notebooks/
│   ├── scripts/
│   └── README.md
│
├── Week_7_spark/
│   ├── data/
│   │   └── taxi_trips.csv
│   ├── notebooks/
│   │   ├── 00_load_dataset.ipynb
│   │   └── week7_spark_fundamentals.ipynb
│   ├── screenshots/
│   └── README.md
│
├── Week_8_delta_lake/
│   ├── data/
│   │   ├── taxi_trips.csv
│   │   └── trips_corrections.csv
│   ├── notebooks/
│   │   ├── 00_load_dataset.ipynb
│   │   └── week8_delta_lake.ipynb
│   ├── screenshots/
│   └── README.md
│
└── README.md
```

---

## 🎯 Key Learning Outcomes

Through these eight weeks of practical assignments, I developed knowledge and hands-on experience in:

- **SQL & Database Management:** Writing analytical queries and working with relational databases.
- **Python Data Engineering:** Building data processing, cleaning and ingestion workflows.
- **Version Control:** Managing source code and collaborating through GitHub.
- **Software Engineering:** Applying modular programming, automated testing and code quality practices.
- **Data Warehousing:** Designing Star Schemas and implementing SCD Type 1 and SCD Type 2 concepts.
- **Cloud Data Platforms:** Working with Azure Databricks and Unity Catalog.
- **Distributed Data Processing:** Using Apache Spark and PySpark for large-scale data transformations.
- **Data Analytics:** Performing aggregations, joins, ranking and SQL-based analytical operations.
- **Delta Lake:** Understanding ACID transactions, MERGE, idempotency and Time Travel.
- **Data Recovery:** Restoring previous table versions and validating data consistency.
- **Performance Optimization:** Applying OPTIMIZE, VACUUM and broadcast join strategies.

---

## 📈 Learning Journey

<p align="center">
  <b>SQL Fundamentals</b> → <b>Python Processing</b> → <b>Git & GitHub</b>
  <br/><br/>
  ↓
  <br/><br/>
  <b>Code Quality & Testing</b> → <b>Data Warehousing</b> → <b>Azure Databricks</b>
  <br/><br/>
  ↓
  <br/><br/>
  <b>Apache Spark & PySpark</b> → <b>Delta Lake & Data Optimization</b>
</p>

This learning journey helped me understand how individual data engineering concepts connect to form reliable data processing, storage and analytical workflows.

---

## 📊 Assignment Summary

| Week | Learning Area | Practical Work |
|:---:|---|---|
| 01 | SQL | Querying, joins, CTEs, window functions |
| 02 | Python | File processing, cleaning, REST API |
| 03 | Git & GitHub | Branching, commits, Pull Requests |
| 04 | Code Design | Refactoring, testing, linting |
| 05 | Data Modelling | Star Schema, SCD Type 2 |
| 06 | Databricks | Unity Catalog, volumes, SQL analytics |
| 07 | Apache Spark | DataFrames, joins, window functions, Spark SQL |
| 08 | Delta Lake | MERGE, ACID, Time Travel, RESTORE, OPTIMIZE, VACUUM |

---

## 🔗 Connect With Me

<p align="center">
  <a href="https://github.com/riteshdeshmukh1515">
    <img src="https://img.shields.io/badge/GitHub-riteshdeshmukh1515-181717?style=for-the-badge&logo=github" />
  </a>
  <a href="https://github.com/riteshdeshmukh1515/CELEBAL_CLE">
    <img src="https://img.shields.io/badge/Repository-CELEBAL__CLE-blue?style=for-the-badge&logo=github" />
  </a>
</p>

**Ritesh Deshmukh**  
B.Tech Computer Engineering Student  
Data Engineering | Data Analytics | AI/ML

---

<p align="center">
  <b>⭐ Thank you for visiting my repository!</b>
  <br/><br/>
  <i>Learning by doing. Building skills through practical implementation.</i>
</p>
