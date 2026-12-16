# 🚀 Celebal Learning Engagement (CLE)

<h3 align="center">Big Data Engineering | Enterprise Data Warehouse | Cloud Data Platforms</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Program-Celebal%20CLE-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Domain-Data%20Engineering-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Assignments-06-success?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge" />
</p>

<p align="center">
  <b>A Hands-on Learning Journey in Data Engineering, SQL, Python, Data Warehousing and Azure Databricks.</b>
</p>

---

## 👨‍💻 About This Repository

**Name:** Ritesh Deshmukh  
**Domain:** Big Data & Enterprise Data Warehouse (EDW)  
**Organization:** Celebal Technologies  
**Program:** Celebal Learning Engagement (CLE)

### 📌 Overview

This repository documents my weekly technical assignments and hands-on learning activities completed as part of the **Celebal Learning Engagement (CLE)** program.

The learning journey focuses on developing practical skills in data engineering, database management, Python programming, software development practices, dimensional modelling and cloud-based data platforms.

Across six weeks, I worked on practical assignments involving SQL analytics, Python-based data processing, Git and GitHub workflows, modular software development, Star Schema implementation with SCD Type 2, and Azure Databricks with Unity Catalog.

Each weekly folder contains the corresponding assignment implementation, code and supporting documentation.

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
- Creating schemas and volumes.
- Uploading datasets into Unity Catalog volumes.
- Working with CSV and Parquet files.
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

## 🛠️ Technologies & Tools

| Category | Technologies |
|---|---|
| Programming Languages | Python, SQL |
| Relational Database | MySQL 8 |
| Data Processing | Pandas |
| Data Formats | CSV, JSON, Parquet |
| API Integration | REST API, Requests |
| Version Control | Git, GitHub |
| Testing Framework | Pytest |
| Code Quality | Ruff |
| Python Configuration | dotenv, TOML |
| Data Warehousing | Star Schema, SCD Type 2 |
| Cloud Platform | Microsoft Azure |
| Data Engineering | Azure Databricks |
| Data Governance | Unity Catalog |
| Storage & Analytics | Delta Lake, Databricks SQL |
| Distributed Processing | PySpark |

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
│   └── Azure Databricks & Unity Catalog
│
└── README.md
```

---

## 🎯 Key Learning Outcomes

Through these six weeks of practical assignments, I developed knowledge and hands-on experience in:

- **SQL & Database Management:** Writing analytical queries and working with relational databases.
- **Python Data Engineering:** Building data processing, cleaning and ingestion workflows.
- **Version Control:** Managing source code and collaborating through GitHub.
- **Software Engineering:** Applying modular programming, automated testing and code quality practices.
- **Data Warehousing:** Designing Star Schemas and implementing SCD Type 2.
- **Cloud Data Platforms:** Working with Azure Databricks and Unity Catalog.
- **Data Analytics:** Exploring datasets and performing SQL-based analytical operations.

---

## 📈 Learning Journey

<p align="center">
  <b>SQL Fundamentals</b> → <b>Python Processing</b> → <b>Git & GitHub</b>
  <br/>
  ↓
  <br/>
  <b>Code Quality & Testing</b> → <b>Data Warehousing</b> → <b>Azure Databricks</b>
</p>

This learning journey helped me understand how individual data engineering concepts connect to form practical data processing and analytical workflows.

---

## 📊 Assignment Summary

| Learning Area | Practical Work |
|---|---|
| SQL | Querying, joins, CTEs, window functions |
| Python | File processing, cleaning, REST API |
| Git & GitHub | Branching, commits, Pull Requests |
| Code Design | Refactoring, testing, linting |
| Data Modelling | Star Schema, SCD Type 2 |
| Databricks | Unity Catalog, volumes, SQL analytics |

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
  <br/>
  <i>Learning by doing. Building skills through practical implementation.</i>
</p>
