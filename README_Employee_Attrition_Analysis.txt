PROJECT 2 – EMPLOYEE ATTRITION ANALYSIS

1. Project Overview

This project analyses employee attrition using SQL to identify patterns associated with employee turnover, compensation, overtime, job satisfaction and workforce demographics.

2. Tools and Dataset

Tool: MySQL Workbench

Database table: employee attrition

Total employees: 199

Employees who left: 30

Employees who stayed: 169

Departments: Sales, Research & Development and Human Resources

3. Analytical Approach

The project contains 30 analytical questions:

10 univariate questions

10 bivariate questions

10 multivariate questions

The analysis examines workforce characteristics and relationships between employee attrition and workplace factors.

4. SQL Techniques Used

SELECT and WHERE

GROUP BY and ORDER BY

COUNT, SUM, AVG, MIN and MAX

CASE WHEN statements

Subqueries

Percentage calculations

Conditional aggregation

Standard deviation

Pearson correlation calculations

Employee segmentation

5. Key Findings

Total employees: 199

Overall attrition rate: 15.08%

Employee retention proportion: 84.92%

Average employee age: 37.42 years

Minimum employee age: 19 years

Maximum employee age: 59 years

Average monthly income: 6,185.19

Average total working experience: 11.31 years

Female employees: 82

Male employees: 117

Research & Development employees: 142

Employees working overtime: 58

Employees not working overtime: 141

Average monthly income of employees who left: 4,765.23

Average monthly income of employees who stayed: 6,437.25

Correlation between age and total working years: 0.6984

Correlation between company tenure and monthly income: 0.5498

6. Numerical Validation

Employee count reconciliation:

30 + 169 = 199 employees

Attrition rate:

30 / 199 x 100 = 15.08%

Retention proportion:

169 / 199 x 100 = 84.92%

Gender distribution:

82 + 117 = 199 employees

Overtime distribution:

58 + 141 = 199 employees

Job satisfaction distribution:

36 + 38 + 62 + 63 = 199 employees

These calculations reconcile with the recorded SQL results.

7. Business Recommendations

Review overtime policies and employee workloads.

Investigate compensation differences associated with employee turnover.

Improve employee engagement and job satisfaction.

Review career development and promotion opportunities.

Develop workforce retention strategies based on validated departmental findings.

8. Technical Review and Limitations

The original SQL script contains recorded results that require comment formatting, incomplete statements and duplicated or incorrectly labelled query outputs.

Some questions refer to median income, although the SQL calculates average income. One multivariate question concerning tenure and pay growth contains a duplicated attrition query and requires correction.

The recorded education field counts also require reconciliation with the total workforce count.

Some employee subgroups contain very few observations, limiting the reliability of their attrition percentages.

The analysis identifies associations rather than proving causation.

Numerical validation was performed using recorded results rather than fresh database execution. The original SQL script requires technical corrections before full batch execution.

9. Conclusion

This project demonstrates SQL skills in human resources analytics, employee segmentation, statistical calculations and workforce retention analysis.

The findings provide a foundation for evidence-based employee retention strategies and organisational decision-making.

Project file: Employee Attrition.sql