# Retail Sales Interactive Web Dashboard

## Project Category
Live Web Project 1 – Data Analytics Portfolio

## Project Overview
This project develops an interactive retail business intelligence web application using Python, Pandas and Streamlit. It enables users to explore sales performance, profitability, customer segments and regional business performance.

## Dataset
Source: GitHub – leonism/sample-superstore

https://github.com/leonism/sample-superstore

## Tools and Technologies
- Python
- Pandas
- Streamlit
- Spyder IDE
- Anaconda
- Google Chrome
- GitHub

## Data Quality and Preparation
- Original records: 10,800
- Records included in analysis: 9,994
- Excluded records: 806
- Missing Region values: 806
- Missing Category values: 806
- Missing Segment values: 806
- Completely empty rows: 0

Records with missing classification fields were excluded from the dashboard analysis.

## Key Performance Indicators
- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Total Unique Orders: 5,009
- Profit Margin: 12.47%

## Dashboard Features
- Interactive regional filters
- Product category filters
- Customer segment filters
- Sales by Category
- Profit by Region
- Monthly Sales Trend
- Sales by Customer Segment
- Dynamic business insights
- Interactive transaction table
- Filtered CSV download functionality
- Numerical reconciliation checks

## Key Business Findings
- Technology generated the highest sales.
- West was the most profitable region.
- Consumer was the largest customer segment by sales.
- Overall profit margin was 12.47%.

## Numerical Validation
1. Category sales reconciliation: PASS
2. Regional profit reconciliation: PASS
3. Segment sales reconciliation: PASS

Validation result: 3 out of 3 checks passed.

The regional filter was also tested successfully. Removing Central updated the KPIs and charts dynamically.

## Technical Challenges and Solutions
The initial Streamlit launch did not establish a working local connection. This was resolved by launching the application through Anaconda Prompt.

The original dataset URL returned an HTTP 404 error. A working Superstore dataset source was substituted and successfully loaded.

## Project File
Live_Web_Retail_Sales_Dashboard.py

## Running the Application
Install the required packages:

    pip install streamlit pandas

Launch the application:

    python -m streamlit run Live_Web_Retail_Sales_Dashboard.py

## Project Status
Dashboard development: Completed.

Local browser testing: Completed.

Numerical reconciliation: Passed.
Public web deployment: Completed successfully.

Public access verification: PASSED (Chrome Incognito mode, no login required).

Live Dashboard:
https://pgda0326-data-analytics-portfolio-342v8sbqemoo7qh5acbkuw.streamlit.app/

Project Status: Completed.

## Conclusion
This project demonstrates interactive web application development, retail data analysis, data quality assessment, numerical reconciliation and business intelligence reporting.

Developed: December 2026.
