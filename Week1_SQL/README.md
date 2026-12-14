# 📘 SQL Practical Assignment
### Filters • Joins • GROUP BY • CTEs • Window Functions

<p align="center">
  <img src="https://img.shields.io/badge/Database-MySQL-blue?style=for-the-badge&logo=mysql" />
  <img src="https://img.shields.io/badge/Language-SQL-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Queries-13-success?style=for-the-badge" />
</p>

---

## 📌 1. Assignment Overview

This assignment focuses on implementing SQL queries using an **E-Commerce Sales Management Database**.

The main purpose is to understand how SQL is used to retrieve, filter, combine, group, and analyze data stored in relational databases.

A total of **13 SQL queries** are implemented, including 10 queries using filters, joins, grouping, and CTEs, along with 3 window function queries.

## 🎯 2. Assignment Objectives

- Create and manage a relational database using MySQL.
- Create tables with primary key and foreign key relationships.
- Insert and retrieve sample records.
- Apply filtering conditions using WHERE, AND, OR, LIKE, and BETWEEN.
- Perform INNER JOIN and LEFT JOIN operations.
- Group records using GROUP BY and HAVING.
- Perform calculations using COUNT(), SUM(), and AVG().
- Implement Common Table Expressions (CTEs).
- Apply window functions for ranking, running totals, and Top-N analysis.

## 🛠️ 3. Tools & Technologies

| Technology | Description |
|---|---|
| 🐬 MySQL 8.0+ | Relational Database Management System |
| 🖥️ MySQL Workbench | SQL query execution and database management |
| 💾 SQL | Database creation and data analysis |

## 🗄️ 4. Database Structure

**Database Name:** `ecommerce_db`

The database contains five related tables:

| Table | Description |
|---|---|
| `customers` | Stores customer information |
| `categories` | Stores product category details |
| `products` | Stores product names, prices, and category IDs |
| `orders` | Stores customer order details |
| `order_items` | Stores products and quantities in each order |

### 🔗 Table Relationships

- Customers → Orders (One-to-Many)
- Categories → Products (One-to-Many)
- Orders → Order Items (One-to-Many)
- Products → Order Items (One-to-Many)

Primary keys and foreign keys are used to maintain relationships between the tables.

## 📚 5. SQL Concepts Implemented

### 01. Filtering Operations
- WHERE
- AND
- OR
- LIKE
- BETWEEN
- IN

### 02. Joins
- INNER JOIN
- LEFT JOIN

### 03. Grouping & Aggregate Functions
- GROUP BY
- HAVING
- COUNT()
- SUM()
- AVG()

### 04. Common Table Expressions (CTEs)
- WITH clause
- Customer-wise spending analysis
- Category-wise average price analysis

### 05. Window Functions
- **RANK():** Ranks products based on their prices.
- **SUM() OVER():** Calculates the running total of product prices.
- **ROW_NUMBER():** Identifies the top two expensive products in each category using PARTITION BY.

## 📝 6. Assignment Query List

| No. | Query Description |
|:---:|---|
| 01 | Find customers from Pune |
| 02 | Find products costing more than ₹1,000 |
| 03 | Find all completed orders |
| 04 | Display customers with their orders |
| 05 | Display products with category names |
| 06 | Count total orders for each customer |
| 07 | Calculate total sales for each product |
| 08 | Find customers who placed more than one order |
| 09 | Calculate customer spending using CTE |
| 10 | Find categories with average product price above ₹1,000 |
| 11 | Rank products based on price |
| 12 | Calculate running total of product prices |
| 13 | Find top two expensive products in each category |

<details>
<summary><b>📊 Query Distribution</b></summary>

| Category | Number of Queries |
|---|:---:|
| Filtering, Joins, GROUP BY and CTEs | 10 |
| Window Functions | 3 |
| **Total** | **13** |

</details>

## ⚙️ 7. How to Execute

Follow these steps to execute the assignment:

1. Install MySQL Server and MySQL Workbench.
2. Open MySQL Workbench and connect to the server.
3. Create the database `ecommerce_db`.
4. Create all five tables.
5. Insert the provided sample records.
6. Execute the 10 SQL queries individually.
7. Execute the 3 window function queries.
8. Verify the query results in the output panel.
9. Refer to the screenshots included in the assignment documentation.

## 📂 8. Assignment Files

| File | Description |
|---|---|
| `README.md` | Assignment overview and instructions |
| `SQL_quries.sql` | SQL queries with comments |
| `Week-1 SQL_Queries_Documentaion` | Query execution results screenshots with theory |

## 🎓 9. Learning Outcomes

After completing this assignment, the following skills are developed:

- Understanding relational database concepts.
- Creating tables and establishing relationships.
- Retrieving and filtering records using SQL.
- Combining data from multiple tables using JOIN operations.
- Performing grouped calculations using aggregate functions.
- Simplifying queries using CTEs.
- Analyzing data using SQL window functions.

## 🏁 10. Conclusion

This assignment provides practical experience in writing and executing SQL queries using MySQL.

By implementing 13 SQL queries, different database concepts such as filtering, joins, grouping, aggregate functions, CTEs, and window functions are explored.

The assignment strengthens the understanding of relational database operations and demonstrates how SQL can be used to retrieve, organize, and analyze data efficiently.

---

<p align="center">
  <b>📘 SQL Practical Assignment</b><br/>
  <i>Learning SQL Through Practical Implementation</i>
</p>
