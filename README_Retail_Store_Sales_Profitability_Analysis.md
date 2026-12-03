# Retail Store Sales and Profitability Analysis

## 1. Project Information

- Portfolio: Data Analysis with Python
- Project Number: 1
- Category: One-File Analysis
- Development Date: 1 December 2026
- Programming Language: Python
- Development Environment: Spyder
- Dataset: Retail_Store_Performance.csv

## 2. Project Overview

This project presents a comprehensive analysis of retail store sales, profitability, regional performance, product categories, monthly sales trends and discount effectiveness using Python.

The analysis transforms raw retail performance data into structured analytical reports, visualisations and actionable business insights to support management decision-making.

## 3. Business Problem

Retail organisations need to understand the performance of their stores, regions and product categories to improve revenue, profitability and operational efficiency.

This project addresses the need to identify high-performing stores, evaluate profitability, understand monthly sales patterns and investigate the relationship between discounts and profit.

## 4. Project Objectives

- Assess and clean retail performance data.
- Calculate key business performance indicators.
- Compare sales across retail stores.
- Evaluate regional profitability.
- Analyse product category performance.
- Identify monthly sales trends.
- Investigate discount and profit relationships.
- Generate professional data visualisations.
- Perform numerical validation.
- Export reproducible analytical reports.
- Provide business recommendations.

## 5. Technologies Used

- Python
- Spyder IDE
- Pandas
- NumPy
- Matplotlib
- Pathlib
- CSV data processing
- Exploratory Data Analysis
- Descriptive statistics
- Correlation analysis

## 6. Dataset Description

The project uses a single CSV dataset containing 700 retail performance records and eight original columns.

| Column | Description |
|---|---|
| Date | Date of recorded retail activity |
| Store | Retail store name |
| Region | Geographical region |
| Category | Product category |
| Units_Sold | Number of units sold |
| Sales | Recorded sales amount |
| Profit | Recorded profit amount |
| Discount | Recorded discount value |

The dataset contains information suitable for store-level, regional, category-level and time-based business analysis.

The original dataset provenance and monetary currency have not been independently confirmed.

## 7. Data Quality Assessment

The Python script performs the following data quality checks:

- Dataset dimensions.
- Column name inspection.
- Missing-value identification.
- Duplicate record detection.
- Data type inspection.
- Date conversion.
- Numeric data conversion.
- Invalid record identification.

## 8. Data Cleaning and Preparation

The data preparation process includes:

1. Removing unnecessary whitespace from column names.
2. Converting the Date column into datetime format.
3. Converting sales, profit, units sold and discount values into numeric formats.
4. Removing unnecessary whitespace from categorical fields.
5. Identifying missing and invalid values.
6. Separating rejected records from valid records.
7. Preserving the original source dataset.

Exact duplicate records are retained because the dataset does not contain a unique transaction identifier. Identical records cannot automatically be assumed to represent erroneous duplicates.

### Data Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 700 |
| Valid records | 700 |
| Rejected records | 0 |
| Record retention rate | 100% |

All 700 records were retained following the implemented cleaning checks.

## 9. Feature Engineering

Two additional analytical fields were created:

### Month

Extracted from the Date column to support monthly sales and profitability analysis.

### Profit Margin Percentage

Calculated using the following formula:

Profit Margin (%) = (Profit / Sales) × 100

Zero sales values are handled to avoid division-by-zero errors.

## 10. Key Performance Indicators

The following results were obtained from the successful Python execution:

| KPI | Result |
|---|---:|
| Total records | 700 |
| Total sales | Approximately 8,355,624 |
| Total profit | Approximately 2,068,083 |
| Total units sold | 9,135 |
| Average sales per record | 11,936.61 |
| Average profit per record | 2,954.41 |
| Overall profit margin | 24.75% |
| Rejected records | 0 |

The sales and profit totals are reported approximately because the console displayed them in rounded scientific notation. The exported KPI summary contains the underlying calculated values.

No currency symbol has been assigned because the dataset currency is unconfirmed.

## 11. Exploratory Data Analysis

The exploratory data analysis examines:

- Total sales.
- Total profit.
- Units sold.
- Average sales.
- Average profit.
- Discount distribution.
- Store performance.
- Regional performance.
- Product category performance.
- Monthly performance.
- Profit margins.
- Relationships between numerical variables.

Descriptive statistics were generated using Pandas.

## 12. Store Performance Analysis

The analysis identified Lakeview Outlet as the highest-performing store by total sales.

The verified sales chart shows the following store ranking:

1. Lakeview Outlet
2. North Point
3. Riverside Mall
4. Central Plaza
5. Downtown Hub

Lakeview Outlet and North Point demonstrate closely comparable sales performance.

Downtown Hub records the lowest total sales among the five stores.

Management should investigate differences in customer demand, product availability, operating conditions and sales strategies before determining the causes of these performance differences.

## 13. Regional Performance Analysis

The North region was identified as the most profitable region.

Regional performance analysis provides management with information to support resource allocation, operational planning and profitability improvement.

Lower-performing regions should be investigated to identify potential opportunities for improvement.

## 14. Product Category Analysis

Footwear was identified as the most profitable product category.

The analysis compares total sales, total profit, units sold and profit margins across product categories.

Management should consider both absolute profit and profit margin when evaluating product category performance.

## 15. Monthly Sales Trend Analysis

April 2024 was identified as the highest-sales month in the analysed dataset.

Monthly performance analysis supports:

- Demand forecasting.
- Inventory planning.
- Staffing decisions.
- Promotional planning.
- Business performance monitoring.

The observed peak represents the analysed dataset period and should not automatically be interpreted as a recurring seasonal pattern.

## 16. Discount and Profit Analysis

The Pearson correlation coefficient between discount and profit was:

**-0.1208**

This indicates a weak negative linear relationship between discount and profit within the analysed dataset.

Higher discounts are associated with slightly lower profits on average, but the relationship is weak.

Correlation does not establish causation. Additional analysis would be required to determine the actual effect of discounts on profitability.

## 17. Data Visualisations

Six visualisations were generated and exported as PNG files:

| File | Visualisation |
|---|---|
| 01_Sales_by_Store.png | Horizontal bar chart of store sales |
| 02_Profit_by_Region.png | Regional profit bar chart |
| 03_Category_Performance.png | Sales and profit comparison by category |
| 04_Monthly_Sales_Trend.png | Monthly sales line chart |
| 05_Discount_vs_Profit.png | Discount and profit scatter plot |
| 06_Category_Profit_Margin.png | Category profit margin bar chart |

All six exported visualisation files were confirmed present.

The first chart was opened and visually inspected. Its store ranking agrees with the calculated business insights.

## 18. Numerical Validation

The Python script includes automated numerical validation checks covering:

- Original record count reconciliation.
- Valid and rejected record reconciliation.
- Missing-value checks after cleaning.
- Total sales reconciliation.
- Total profit reconciliation.
- Total units sold reconciliation.
- Grouped record count reconciliation.

These checks were applied across store, region, category, monthly and discount performance summaries.

The successful Python execution returned:

**ALL NUMERICAL VALIDATION TESTS PASSED**

### Record Count Verification

700 original records = 700 valid records + 0 rejected records.

### Profit Margin Verification

Using the rounded reported totals:

(2,068,083 / 8,355,624) × 100 ≈ 24.75%

The calculated profit margin agrees with the reported KPI.

## 19. Key Business Findings

- Lakeview Outlet achieved the highest total sales.
- North Point closely followed Lakeview Outlet.
- Downtown Hub recorded the lowest total sales.
- North was the most profitable region.
- Footwear was the most profitable product category.
- April 2024 achieved the highest monthly sales.
- Overall profit margin was approximately 24.75%.
- Discount and profit demonstrated a weak negative correlation.
- All 700 records passed the implemented data cleaning checks.

## 20. Business Recommendations

1. Review successful sales practices at Lakeview Outlet and North Point.
2. Investigate the lower sales performance of Downtown Hub.
3. Evaluate opportunities to improve profitability in lower-performing regions.
4. Consider Footwear performance when reviewing product investment decisions.
5. Use monthly sales trends to support inventory and staffing planning.
6. Evaluate discount strategies alongside sales volume and profitability.
7. Avoid making causal conclusions from correlation alone.
8. Monitor retail performance indicators regularly.

## 21. Exported Analytical Reports

The Python script automatically creates an output folder named:

Python_Retail_Analysis_Results

The folder contains 17 exported files.

### CSV Analytical Reports

- Category_Performance.csv
- Cleaned_Retail_Data.csv
- Correlation_Analysis.csv
- Descriptive_Statistics.csv
- Discount_Performance.csv
- KPI_Summary.csv
- Monthly_Performance.csv
- Regional_Performance.csv
- Rejected_Records.csv
- Store_Performance.csv

### PNG Visualisations

- 01_Sales_by_Store.png
- 02_Profit_by_Region.png
- 03_Category_Performance.png
- 04_Monthly_Sales_Trend.png
- 05_Discount_vs_Profit.png
- 06_Category_Profit_Margin.png

### Business Report

- Business_Insights.txt

All 17 output files were confirmed present in the generated results folder.

## 22. Project Files

The complete project includes:

- Retail_Store_Sales_Profitability_Analysis.py
- Retail_Store_Performance.csv
- README_Retail_Store_Sales_Profitability_Analysis.md
- Python_Retail_Analysis_Results folder

## 23. How to Run the Project

1. Install Python and the required libraries: Pandas, NumPy and Matplotlib.
2. Place the Python script and original CSV dataset in the same directory.
3. Open the Python script using Spyder or another compatible Python environment.
4. Run Retail_Store_Sales_Profitability_Analysis.py.
5. Review the analytical results displayed in the console.
6. Confirm the numerical validation results.
7. Open the automatically generated results folder.
8. Review the exported CSV reports, visualisations and business insights.

## 24. Skills Demonstrated

- Python programming for data analysis.
- Data loading and inspection.
- Data cleaning and preparation.
- Feature engineering.
- Exploratory data analysis.
- Descriptive statistics.
- Business KPI development.
- Data aggregation and grouping.
- Time-based analysis.
- Correlation analysis.
- Data visualisation.
- Numerical validation.
- Automated report generation.
- Business interpretation.
- Technical documentation.

AI assistance was used to support script development and documentation. The script was executed in Spyder, and the resulting numerical outputs and exported files were reviewed.

## 25. Project Limitations

- The dataset contains 700 records.
- Dataset provenance and currency remain unconfirmed.
- No unique transaction identifier is available.
- Exact duplicate records cannot be conclusively identified as erroneous.
- Correlation does not establish causation.
- Monthly trends are limited to the available dataset period.
- Five of the six charts have not been individually inspected visually.
- The analysis is descriptive rather than predictive.

## 26. Future Improvements

Potential future developments include:

- Interactive retail dashboards.
- Sales forecasting.
- Advanced discount effectiveness analysis.
- Store performance benchmarking.
- Product-level profitability analysis.
- Customer segmentation where customer identifiers are available.
- Integration with live retail databases.
- Automated periodic reporting.

## 27. Conclusion

The Retail Store Sales and Profitability Analysis project demonstrates the practical application of Python to business data analysis.

The project successfully processed 700 retail performance records, calculated key performance indicators, evaluated store and regional performance, analysed product categories, investigated monthly trends and assessed discount-profit relationships.

The analysis identified Lakeview Outlet as the highest-sales store, North as the most profitable region and Footwear as the most profitable category.

The project achieved an overall profit margin of approximately 24.75%.

All implemented numerical validation tests passed, and 17 analytical output files were successfully generated and confirmed present.

## 28. Project Status

Python script development, data cleaning, exploratory data analysis, KPI calculations, visualisation generation, numerical validation and analytical report exports have been successfully completed.

The exported files have been verified for presence, and the first chart has been visually inspected.

This project represents the first One-File Analysis project within the Data Analysis with Python portfolio.

Final portfolio packaging and submission remain outstanding.