NORTHWIND SALES AND CUSTOMER PERFORMANCE ANALYSIS
SQL Portfolio Project 4
Multi-Table Relational Database Analysis

PROJECT OBJECTIVE

Analyse sales performance, customer purchasing behaviour, product performance and monthly revenue trends using a relational SQL database.

TOOLS AND TECHNOLOGIES

- MySQL Workbench 8.0
- Structured Query Language (SQL)
- Northwind relational database

DATABASE TABLES

- customers
- orders
- order_details
- products
- suppliers

DATA PREPARATION AND VALIDATION

- Counted customer records.
- Counted orders, products, order details and suppliers.
- Inspected foreign key relationships using information_schema.KEY_COLUMN_USAGE.
- Identified orders without matching order details.
- Calculated aggregate order quantities and revenue for validation.

SQL TECHNIQUES DEMONSTRATED

- SELECT statements
- COUNT and COUNT DISTINCT
- SUM and ROUND
- INNER JOIN
- LEFT JOIN
- GROUP BY
- ORDER BY
- Subqueries
- DATE_FORMAT
- NULL checks
- Foreign key relationship inspection

ANALYSIS PERFORMED

1. Total customer count.
2. Database table record counts.
3. Foreign key relationship inspection.
4. Customer ranking by total orders.
5. Product performance by quantity sold and sales revenue.
6. Customer performance by order volume and revenue.
7. Monthly sales and order trends.
8. Overall quantity and revenue calculations.
9. Identification of orders without matching order details.

REVENUE CALCULATION

Discount-adjusted revenue was calculated using:

Quantity x Unit Price x (1 - Discount)

Revenue values were aggregated and rounded to two decimal places.

DATA VALIDATION

COUNT DISTINCT was used to prevent duplicate order counts when joining orders with order details.

LEFT JOIN was used to retain customers without orders and identify orders without matching order details.

Aggregate revenue and quantity calculations provide a basis for cross-checking detailed analytical results.

BUSINESS APPLICATIONS

- Identify high-value customers.
- Identify products generating the highest sales revenue.
- Monitor monthly sales performance.
- Support customer retention strategies.
- Support inventory and product planning.
- Investigate incomplete order records.

LIMITATIONS

The analysis uses historical sample database records. Calculated revenue represents discount-adjusted order-line sales rather than confirmed net profit or collected payments.

Numerical query results should be verified in MySQL Workbench before final submission.

CONCLUSION

This project demonstrates the ability to analyse multiple related database tables, inspect relational structures, calculate business performance metrics and identify potential data quality issues using SQL.

PROJECT FILE

Northwind Sales and Customer Performance Analysis.sql