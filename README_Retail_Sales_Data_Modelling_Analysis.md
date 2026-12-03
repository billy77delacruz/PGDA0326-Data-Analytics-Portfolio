# Retail Sales and Customer Data Modelling Analysis

## 1. Project Information

- Portfolio: Data Analysis with Python
- Project Number: 5
- Category: Multi-Table Data Modelling
- Development Date: 1 December 2026
- Programming Language: Python
- Development Environment: Spyder
- Libraries: Pandas, NumPy, Matplotlib and Pathlib

## 2. Project Overview

This project demonstrates Python-based multi-table data modelling, retail sales analysis, customer intelligence, product performance evaluation and business intelligence reporting.

Three separate source datasets are integrated into a unified analytical model using validated many-to-one relationships.

## 3. Business Problem

Retail organisations need to understand customer purchasing behaviour, product demand, regional sales performance and customer segment contributions to support effective commercial decision-making.

Integrating transactional data with customer and product dimensions enables more meaningful analysis than examining individual datasets separately.

## 4. Project Objectives

- Integrate three related source datasets.
- Establish and validate table relationships.
- Assess data quality.
- Preserve recorded sales values.
- Calculate key performance indicators.
- Analyse customer and product performance.
- Evaluate regional and customer segment performance.
- Identify monthly and quarterly sales trends.
- Investigate reference price differences.
- Generate analytical visualisations and business recommendations.

## 5. Source Datasets

| Dataset | Records | Columns |
|---|---:|---:|
| Fact_Sales.csv | 300 | 6 |
| Dim_Customer.csv | 6 | 4 |
| Dim_Product.csv | 5 | 4 |

The project uses existing datasets. Original dataset provenance and redistribution permissions require confirmation before public publication.

## 6. Fact Table

Fact_Sales contains individual sales records.

Fields:

- SalesKey
- DateKey
- ProductKey
- CustomerKey
- Quantity
- SalesAmount

The analytical grain is one record per SalesKey.

SalesAmount is retained as the primary recorded sales measure.

## 7. Customer Dimension

Dim_Customer contains customer information.

Fields:

- CustomerKey
- CustomerName
- Region
- Segment

CustomerKey is the primary relationship key.

This dimension enables customer, regional and customer segment analysis.

## 8. Product Dimension

Dim_Product contains product information.

Fields:

- ProductKey
- ProductName
- Category
- UnitPrice

ProductKey is the primary relationship key.

This dimension enables product, category, quantity and reference price analysis.

## 9. Data Model Architecture

The project implements a star-schema-style data model consisting of one fact table and two dimension tables.

Relationship 1:

Dim_Customer.CustomerKey (One) → Fact_Sales.CustomerKey (Many)

Relationship 2:

Dim_Product.ProductKey (One) → Fact_Sales.ProductKey (Many)

Both relationships are implemented using Pandas left joins with many-to-one cardinality validation.

Date attributes are derived directly from Fact_Sales.DateKey.

## 10. Data Quality Assessment

The analytical workflow assesses:

- Source table dimensions.
- Column names.
- Data types.
- Missing values.
- Duplicate records.
- Unique values.
- Primary key integrity.
- Foreign key matching.

The assessment is exported as Data_Quality_Report.csv.

## 11. Data Cleaning

Data preparation includes:

- Column name standardisation.
- Duplicate removal.
- Relationship key standardisation.
- Numerical data conversion.
- Date conversion.
- Invalid record identification.
- Missing essential field assessment.

Rejected records are exported separately to maintain transparency.

## 12. Primary Key Validation

The Python script validates the uniqueness of:

- SalesKey
- CustomerKey
- ProductKey

The dimension keys are also checked for missing values.

These checks help prevent unintended duplication during table integration.

## 13. Relationship Validation

The final execution confirmed that both dimension relationships matched successfully.

| Relationship | Unmatched Records |
|---|---:|
| Sales to Customer | 0 |
| Sales to Product | 0 |

The Python console displayed:

ALL DIMENSION RELATIONSHIPS MATCHED

No unmatched customer or product records were reported.

## 14. Integrated Data Model

The three source tables were combined into a unified analytical dataset.

The integrated model contains sales transactions, customer attributes, product attributes and derived analytical fields.

The model was exported as:

Integrated_Retail_Data_Model.csv

## 15. Feature Engineering

Additional analytical fields include:

- SaleDate
- Year
- Month
- Quarter
- Weekday
- Reference_Value
- Price_Value_Difference
- Recorded_Value_Per_Unit

Reference value is calculated as:

Quantity × UnitPrice

Price value difference is calculated as:

SalesAmount − Reference_Value

Recorded value per unit is calculated as:

SalesAmount ÷ Quantity

Zero quantities are handled to avoid division-by-zero errors.

## 16. Key Performance Indicators

| Metric | Result |
|---|---:|
| Original sales records | 300 |
| Analysed sales records | 300 |
| Average transaction value | 28,267.81 |
| Distinct customers | 6 |
| Distinct products | 5 |
| Unmatched customer records | 0 |
| Unmatched product records | 0 |
| Records with reference price differences | 300 |

Based on the displayed rounded average, total recorded sales are approximately 8.48 million.

The exact total sales and quantity figures are available in KPI_Summary.csv.

The currency has not been independently confirmed.

## 17. Confirmed Business Findings

| Performance Indicator | Result |
|---|---|
| Highest sales customer | Nova Enterprises |
| Highest sales product | LED Monitor |
| Highest sales category | Electronics |
| Highest sales region | North |
| Highest sales segment | Enterprise |
| Highest sales month | June 2024 |

These findings were displayed in the Python console following successful execution.

## 18. Customer Performance Analysis

Customer performance is evaluated using:

- Recorded sales.
- Transaction counts.
- Total quantity.
- Average transaction value.
- Sales contribution percentages.

Nova Enterprises was identified as the highest sales customer.

Customer concentration should be monitored to assess commercial dependency on individual customers.

## 19. Product Performance Analysis

Product performance is evaluated using recorded sales and quantities.

LED Monitor was identified as the highest sales product.

Electronics was identified as the highest sales category.

Sales value and quantity should be evaluated separately because high sales value does not necessarily indicate the highest unit demand.

## 20. Regional Performance Analysis

Customer region information was integrated with sales transactions.

The North region generated the highest recorded sales within the analysed dataset.

Regional comparisons can support commercial planning and resource allocation.

## 21. Customer Segment Analysis

Customer segment performance was evaluated using transaction counts, recorded sales and quantities.

Enterprise was identified as the highest sales segment.

Further analysis could investigate customer concentration and purchasing patterns across segments.

## 22. Time-Based Analysis

The project derives calendar attributes from DateKey.

Analytical coverage includes:

- Monthly sales performance.
- Quarterly sales performance.
- Weekday sales performance.

June 2024 was identified as the highest sales month within the dataset.

## 23. Reference Price Reconciliation

The project compares recorded SalesAmount against the reference value calculated using Quantity multiplied by UnitPrice.

All 300 analysed records showed reference price differences under the implemented comparison tolerance.

The original recorded sales amounts were preserved.

The differences could reflect pricing adjustments, discounts, source data conventions or other factors. However, the available data does not establish their actual cause.

The reconciliation results were exported as:

Price_Reconciliation.csv

## 24. Customer and Category Matrix

A customer-category matrix was generated using Pandas pivot table functionality.

The matrix summarises recorded sales across customers and product categories.

It provides a foundation for evaluating customer purchasing preferences and product category concentration.

## 25. Numerical Validation

The script implements automated checks covering:

- Source record reconciliation.
- Preservation of valid sales records.
- Sales key uniqueness.
- Sales amount reconciliation before and after integration.
- Quantity reconciliation.
- Customer relationship matching.
- Product relationship matching.
- Analytical segment totals.
- Customer-category matrix reconciliation.

The script completed successfully after the implemented validation checks.

## 26. Analytical Visualisations

Ten PNG visualisations were generated:

1. Sales by Customer
2. Sales by Product
3. Sales by Category
4. Sales by Region
5. Sales by Customer Segment
6. Monthly Sales Trend
7. Quantity by Product
8. Quarterly Sales
9. Quantity versus Recorded Sales
10. Customer Category Matrix

## 27. Exported CSV Reports

The following 18 CSV files were generated:

- Category_Performance.csv
- Correlation_Matrix.csv
- Customer_Category_Matrix.csv
- Customer_Performance.csv
- Customer_Segment_Performance.csv
- Data_Quality_Report.csv
- Descriptive_Statistics.csv
- Integrated_Retail_Data_Model.csv
- KPI_Summary.csv
- Monthly_Performance.csv
- Price_Reconciliation.csv
- Product_Performance.csv
- Quarterly_Performance.csv
- Regional_Performance.csv
- Rejected_Records.csv
- Relationship_Validation.csv
- Unmatched_Relationship_Records.csv
- Weekday_Performance.csv

## 28. Documentation Reports

Two additional text reports were generated:

- Business_Insights.txt
- Data_Model_Documentation.txt

These reports document the analytical findings, recommendations, model architecture and limitations.

## 29. Output Verification

The results folder was opened in Windows File Explorer.

A total of 30 output files were confirmed present:

- 10 PNG visualisations.
- 18 CSV analytical reports.
- 2 text documentation reports.

The individual contents of all exported files have not been independently inspected.

## 30. Business Recommendations

- Monitor customer sales concentration.
- Evaluate product and category performance regularly.
- Investigate regional sales differences.
- Review customer segment purchasing patterns.
- Investigate reference price discrepancies.
- Monitor monthly and quarterly sales trends.
- Use quantity analysis to evaluate product demand.
- Obtain cost information before assessing profitability.
- Validate dimension relationships whenever source data is refreshed.
- Maintain documented and reproducible analytical procedures.

## 31. Analytical Limitations

The dataset contains a relatively small number of sales records, customers and products.

Recorded SalesAmount is treated as the primary sales measure.

Quantity multiplied by UnitPrice represents a reference value rather than a verified transaction amount.

Reference price differences cannot automatically be classified as discounts.

Profitability cannot be calculated without reliable cost information.

Currency has not been independently confirmed.

Correlation does not establish causation.

The findings apply to the analysed dataset and should not automatically be generalised to a wider retail population.

Dataset provenance and redistribution permissions require confirmation.

## 32. AI-Assisted Development

ChatGPT was used to assist with analytical planning, Python script development, validation design and README documentation.

The source table structures were inspected before developing the analytical script.

The recorded sales measure was preserved rather than replacing it with calculated reference prices.

The completed script was executed in Spyder, and the resulting relationship status and business insights were reviewed.

The generated output files were subsequently confirmed present using Windows File Explorer.

## 33. Project Files

Main Python script:

Retail_Sales_Data_Modelling_Analysis.py

Source datasets:

- Fact_Sales.csv
- Dim_Customer.csv
- Dim_Product.csv

Output folder:

Python_Retail_Modelling_Results

Documentation:

README_Retail_Sales_Data_Modelling_Analysis.md

## 34. Instructions for Execution

1. Install Python with Pandas, NumPy and Matplotlib.
2. Place the three source CSV files in the same directory as the Python script.
3. Open the Python script in Spyder.
4. Execute the complete script.
5. Review the numerical validation results.
6. Confirm that all dimension relationships match.
7. Open the automatically generated results folder.
8. Review the exported analytical reports and visualisations.

## 35. Conclusion

The Retail Sales and Customer Data Modelling Analysis project demonstrates practical Python-based multi-table integration, data preparation, relationship validation, exploratory data analysis and business intelligence reporting.

The project successfully integrated 300 sales records with customer and product dimensions.

Both dimension relationships matched successfully, with zero unmatched customer or product records.

Nova Enterprises, LED Monitor, Electronics, North and Enterprise were identified as the highest-performing customer, product, category, region and segment respectively, based on recorded sales.

June 2024 was identified as the highest sales month.

The analytical workflow generated 30 output files, including ten visualisations, 18 CSV reports and two documentation reports.

## 36. Project Status

Python script development, multi-table integration, implemented numerical validation, analytical execution and output generation have been completed.

The Python console displayed:

ALL DIMENSION RELATIONSHIPS MATCHED

PROJECT ANALYSIS COMPLETED SUCCESSFULLY

This project represents the second Multi-Table Data Modelling project and the fifth overall project within the Data Analysis with Python portfolio.

Final portfolio packaging, dataset redistribution checks and academic submission remain outstanding.