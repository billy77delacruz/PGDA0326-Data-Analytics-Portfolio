# Customer Churn Interactive Web Dashboard

## Project Category
Live Web Project 2 – Data Analytics Portfolio (PGDA0326)

## Project Overview
This interactive web application analyses telecommunications customer churn using Python, Pandas and Streamlit. It enables users to investigate customer retention, contract performance, payment methods, internet services and customer tenure.

## Dataset
Source: IBM Telco Customer Churn Dataset.

https://github.com/IBM/telco-customer-churn-on-icp4d

## Tools and Technologies
- Python
- Pandas
- Streamlit
- Spyder
- Anaconda
- GitHub
- Streamlit Community Cloud

## Data Quality and Preparation
- Original customer records: 7,043
- Cleaned customer records: 7,043
- Missing or invalid TotalCharges values: 11
- Missing TotalCharges values were retained because the primary churn indicators do not depend on this field.
- Numerical data conversion and duplicate customer handling were implemented.

## Key Performance Indicators
- Total customers: 7,043
- Customers churned: 1,869
- Customers retained: 5,174
- Overall churn rate: 26.54%
- Average monthly charge: $64.76
- Churned customers' monthly charges: $139,130.85

## Dashboard Features
- Six KPI cards
- Four analytical charts
- Interactive contract type filter
- Interactive internet service filter
- Interactive payment method filter
- Customer retention insights
- Contract performance summary
- Filtered customer records
- Downloadable CSV functionality
- Alternative dataset upload functionality
- Automated numerical validation

## Business Insights
- Month-to-month contracts have the highest churn rate at 42.71%.
- One-year contracts have a churn rate of 11.27%.
- Two-year contracts have a churn rate of 2.83%.
- Fibre optic customers have the highest observed churn rate among internet service categories.
- Electronic check customers have the highest observed churn rate among payment methods.

## Business Recommendations
- Investigate retention incentives for month-to-month customers.
- Evaluate customer satisfaction among fibre optic subscribers.
- Investigate payment-related customer experience.
- Strengthen customer engagement during the early months of service.

These findings represent observed associations and do not establish causation.

## Numerical Validation
- Customer count reconciliation: PASS
- Contract churn reconciliation: PASS
- Internet service churn reconciliation: PASS
- Payment method churn reconciliation: PASS
- Tenure churn reconciliation: PASS

Total validation checks passed: 5/5.

## Interactive Filter Testing
Removing month-to-month contracts reduced the customer population from 7,043 to 3,168.

All five numerical validation checks continued to pass.

Interactive filter test: PASSED.

## Project File
Live_Web_Customer_Churn_Dashboard.py

## Running the Application
Install the required packages:

    pip install streamlit pandas

Launch the application:

    python -m streamlit run Live_Web_Customer_Churn_Dashboard.py

## Project Status
Dashboard development: Completed.

Local browser testing: Completed.

Numerical validation: Passed.

Interactive filter testing: Passed.
Public web deployment: Completed successfully.

## Conclusion
This project demonstrates interactive web application development, customer churn analysis, data quality assessment, numerical reconciliation and business intelligence reporting.

Development was supported by AI-assisted coding and verified through local browser testing and numerical reconciliation.

Public web deployment: Completed successfully.

Public access verification: PASSED (Chrome Incognito mode, no login required).

Live Dashboard:
https://pgda0326-data-analytics-portfolio-aubjthc5z2chekljmbnw6m.streamlit.app/

Project Status: Completed.
