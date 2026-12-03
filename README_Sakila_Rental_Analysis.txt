SAKILA FILM RENTAL AND REVENUE ANALYSIS
SQL Portfolio Project 5
Multi-Table Relational Database Analysis

PROJECT OBJECTIVE

Analyse film rental activity, customer spending, film category popularity and store revenue performance using a relational SQL database.

TOOLS AND TECHNOLOGIES

- MySQL Workbench 8.0
- Structured Query Language (SQL)
- Sakila relational database

DATABASE TABLES

- customer
- film
- rental
- payment
- store
- category
- film_category
- inventory

DATA PREPARATION AND VALIDATION

- Counted customer, film, rental, payment and store records.
- Inspected foreign key relationships using information_schema.KEY_COLUMN_USAGE.
- Calculated total payment revenue.
- Identified revenue associated with payments without a rental ID.
- Used distinct rental counts to avoid duplicate counting when joining payment records.

SQL TECHNIQUES DEMONSTRATED

- SELECT statements
- COUNT and COUNT DISTINCT
- SUM and ROUND
- INNER JOIN
- LEFT JOIN
- GROUP BY
- ORDER BY
- Subqueries
- CONCAT
- CASE WHEN
- NULL checks
- LIMIT
- Foreign key relationship inspection

ANALYSIS PERFORMED

1. Database record counts across five tables.
2. Foreign key relationship inspection.
3. Film category ranking by rental volume.
4. Top 10 customers ranked by total payment revenue.
5. Store performance by rental volume and associated payment revenue.
6. Total payment revenue and unlinked revenue validation.

REVENUE CALCULATION

Revenue was calculated by summing payment amounts and rounding the results to two decimal places.

Store-level revenue was attributed to the store associated with the rented inventory.

DATA VALIDATION

COUNT DISTINCT was used to reduce duplicate rental counting when joining rental and payment records.

LEFT JOIN was used to retain rental records without matching payments in the store analysis.

CASE WHEN was used to calculate revenue from payments without an associated rental ID.

Overall payment revenue provides a reference for reconciling store-level revenue and investigating unlinked payments.

BUSINESS RECOMMENDATIONS

- Prioritise popular film categories when planning inventory.
- Identify high-value customers for loyalty programmes.
- Compare rental activity and revenue across stores.
- Investigate payments without associated rental records.
- Use rental demand to support inventory allocation and promotional decisions.

LIMITATIONS

The analysis uses historical sample database records.

Revenue represents recorded payment amounts rather than net profit.

Customer rental counts in the customer ranking are based on distinct rental IDs recorded in the payment table.

Numerical query results require final verification in MySQL Workbench before submission.

CONCLUSION

This project demonstrates the ability to analyse multiple related database tables, inspect database relationships, evaluate customer and store performance, calculate revenue and perform data validation using SQL.

PROJECT FILE

Sakila Film Rental and Revenue Analysis.sql