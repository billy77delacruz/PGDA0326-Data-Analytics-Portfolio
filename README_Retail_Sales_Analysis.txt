PROJECT 1 – RETAIL SALES DATA ANALYSIS

1. Project Overview

This project analyses retail sales transactions using SQL to identify revenue trends, customer purchasing behaviour and product category performance.

2. Tools and Dataset

Tool: MySQL Workbench

Database table: retail_sales_dataset

Total transactions: 1,000

Unique customers: 1,000

Product categories: Electronics, Clothing and Beauty

Recorded sales period: January 2023 to January 2024

3. Analytical Approach

The project contains 30 analytical questions:

10 univariate questions

10 bivariate questions

10 multivariate questions

4. SQL Techniques Used

SELECT, WHERE and GROUP BY

ORDER BY and LIMIT

COUNT, SUM, AVG, MIN and MAX

CASE WHEN statements

Date and time functions

Common Table Expressions (CTEs)

ROW_NUMBER window functions

5. Key Findings

Total sales revenue: 456,000

Average transaction value: 456

Total quantity sold: 2,514 units

Highest transaction value: 2,000

Lowest transaction value: 25

Electronics revenue: 156,905

Clothing revenue: 155,580

Beauty revenue: 143,515

Clothing recorded the highest transaction count: 351

May 2023 recorded the highest monthly revenue: 53,150

Saturday generated the highest revenue by weekday: 78,815

6. Numerical Validation

Category revenue reconciliation:

156,905 + 155,580 + 143,515 = 456,000

Average transaction value:

456,000 / 1,000 = 456

Total quantity reconciliation:

849 + 894 + 771 = 2,514 units

These calculations agree with the recorded SQL results.

7. Business Recommendations

Prioritise Electronics for revenue growth opportunities.

Maintain sufficient Clothing inventory to support customer demand.

Consider promotional campaigns during lower-performing months.

Use customer demographic analysis to develop targeted marketing strategies.

8. Technical Review and Limitations

The original script contains recorded query outputs, some of which require SQL comment formatting. Certain statements require syntax corrections before the complete script can be executed as a single batch.

Some monthly analyses combine the same calendar month across different years. The dataset currency is not specified in the script.

The numerical checks above were performed using recorded results rather than a fresh database execution.

9. Conclusion

This project demonstrates SQL skills in retail sales analysis, customer segmentation, revenue reporting, aggregation and advanced analytical queries.

The analysis provides useful insights for data-driven retail business decisions.

Project file: Retail Sales Dataset.sql