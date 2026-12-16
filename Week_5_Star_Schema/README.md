# 🚀 Week 5 – Trips Data Warehouse: Star Schema with SCD Type 2

### SQL • MySQL • Data Warehousing • Star Schema • SCD Type 2

## 📌 Overview

This repository contains my Week 5 practical assignment focused on designing and implementing a **Trips Data Warehouse using a Star Schema in MySQL**.

The assignment demonstrates how to organize trip-related data into fact and dimension tables, implement Slowly Changing Dimension Type 2 (SCD Type 2), and perform analytical queries using SQL.

The project uses synthetic taxi trip data to demonstrate data warehouse concepts, historical tracking, and data analysis.

## 📅 Week 5 – Data Warehousing Assignment

**Topic:** Trips Data Warehouse – Star Schema with SCD Type 2

### Tasks Completed

- Designed a Star Schema with one fact table and three dimension tables.
- Created the `fact_trips` table to store trip-level transactional data.
- Created dimension tables: `dim_date`, `dim_payment_type`, and `dim_zone`.
- Implemented primary keys, foreign keys, and surrogate keys.
- Created staging tables to simulate source data.
- Loaded date and payment type dimensions.
- Implemented SCD Type 2 on the zone dimension to maintain historical changes.
- Developed stored procedures for loading zone dimensions and fact records.
- Implemented point-in-time lookup to associate trips with the correct historical zone version.
- Tested SCD Type 2 updates, new zone insertion, and idempotency.
- Performed analytical queries and data integrity checks.

**Tools:** MySQL 8.0+ and MySQL Workbench

## ⭐ Star Schema Design

The data warehouse contains one fact table and three dimension tables.

| Table | Type | Purpose |
|---|---|---|
| `fact_trips` | Fact Table | Stores one record per taxi trip and its measures. |
| `dim_date` | Dimension | Stores calendar date information for 2026. |
| `dim_payment_type` | Dimension | Stores available payment methods. |
| `dim_zone` | Dimension (SCD Type 2) | Maintains zone details and historical versions. |

The `dim_zone` dimension is role-playing because it is connected to the fact table through both pickup and dropoff zone keys.

## 🔄 SCD Type 2 Implementation

Implemented **Slowly Changing Dimension Type 2 (SCD Type 2)** on the `dim_zone` table to maintain historical records whenever zone information changes.

### Key Concepts

- **Surrogate Key (`zone_key`):** Unique key for every version of a zone.
- **Business Key (`zone_id`):** Identifies the original zone across different versions.
- **Tracked Attributes:** `zone_name`, `borough`, and `service_zone`.
- **Effective Start Date:** Date from which a version becomes valid.
- **Effective End Date:** Date until which a version remains valid.
- **Current Flag:** Identifies the currently active version.
- **Version Number:** Tracks the version history of a zone.

### SCD Type 2 Process

1. Expire existing records when tracked attributes change.
2. Insert a new record with an updated surrogate key and version number.
3. Keep unchanged records untouched.
4. Insert new records for newly introduced zones.
5. Use NULL-safe comparisons to detect changes and support idempotent execution.

## 🧪 Demo Scenario

The assignment uses a synthetic taxi trip dataset to demonstrate historical data tracking.

- **Initial Load (01 January 2026):** Loaded 8 zones and 240 trips covering January to June.
- **Zone Changes (01 July 2026):**
  - Zone 4 – Harbor Point: Borough changed from Brooklyn to Queens.
  - Zone 6 – Airport Terminal: Service zone changed from Yellow Zone to Airports.
  - Zone 9 – Tech Park: Added as a new zone.
- **SCD Type 2 Execution:** Expired 2 existing versions and inserted 3 new versions.
- **Idempotency Check:** Second execution resulted in 0 expired and 0 inserted records.
- **Final Load:** Added another 120 trips for July and August.

The analytical queries demonstrate that historical trips retain their original zone information, while current zone reporting reflects the latest updates.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| MySQL 8.0+ | Database creation and management |
| SQL | Data manipulation and analytical queries |
| Stored Procedures | Automated dimension and fact loading |
| Star Schema | Data warehouse design |
| SCD Type 2 | Historical tracking of dimension changes |
| Foreign Keys | Maintaining relationships between tables |
| MySQL Workbench | SQL execution and database visualization |

## 📂 Repository Structure

```text
Week-5-Star-Schema/
│
├── README.md
│
├── sql/
│   ├── 01_create_schema.sql
│   ├── 02_load_static_dims.sql
│   ├── 03_procedures.sql
│   ├── 04_initial_load.sql
│   ├── 05_scd2_change_demo.sql
│   └── 06_analytics_queries.sql
│
├── output/
│   ├── 01_create_schema_output.txt
│   ├── 02_load_static_dims_output.txt
│   ├── 03_procedures_output.txt
│   ├── 04_initial_load_output.txt
│   ├── 05_scd2_change_demo_output.txt
│   └── 06_analytics_queries_output.txt
│
└── run_all.sh
```

## ▶️ How to Run

### MySQL Assignment

1. Install MySQL Server 8.0 or later.
2. Open MySQL Workbench and connect to your MySQL server.
3. Open the SQL scripts from the `sql/` folder.
4. Execute the scripts in the correct numerical order, from `01` to `06`.
5. Check the `output/` folder for the execution results.

Alternatively, run all scripts using:

```bash
./run_all.sh root -p
```

You can also execute individual scripts using:

```bash
mysql -u root -p < sql/01_create_schema.sql
```

**Note:** The first script drops and recreates the `trips_dw` database. Execute the scripts in numerical order.

## 📊 Project Results

The final data warehouse contains:

| Table | Final Records |
|---|---:|
| `fact_trips` | 360 |
| `dim_zone` | 11 |
| `dim_date` | 365 |
| `dim_payment_type` | 4 |

### Validation Results

- Verified one current record per zone.
- Checked for overlapping zone versions.
- Validated that fact records reference the correct zone version for their trip date.
- Checked foreign key relationships.
- Verified that no trip records were lost.

**All 5 integrity checks returned 0 issues.**

The `output/` folder contains the SQL execution results.

*Note: The taxi trip dataset is synthetic and generated using deterministic formulas. The data volumes and financial amounts are illustrative.*

## 🎯 Learning Outcomes

Through this assignment, I gained practical experience in:

- Understanding Star Schema architecture and data warehouse design.
- Differentiating fact tables and dimension tables.
- Implementing surrogate keys and business keys.
- Working with Slowly Changing Dimension Type 2.
- Maintaining historical changes in dimension records.
- Developing stored procedures in MySQL.
- Performing point-in-time lookups for historical accuracy.
- Writing analytical SQL queries using multiple table joins.
- Validating data integrity and warehouse consistency.

---

**Learning by doing | Week 5 Practical Work**