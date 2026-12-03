# Online Retail Sales and Customer Analysis Dashboard

## PROJECT CATEGORY

Power BI – One-File Analysis Project

## PROJECT OVERVIEW

This project presents an interactive Power BI dashboard designed to analyse online retail transactions, sales performance, customer purchasing behaviour, product performance and geographical revenue distribution.

The dashboard transforms transactional retail data into meaningful business insights through data visualisation, DAX calculations, key performance indicators and interactive filters.

## BUSINESS OBJECTIVES

* Evaluate overall retail sales performance.
* Analyse revenue trends over time.
* Identify the highest-performing products.
* Identify the top 10 customers by net revenue.
* Compare revenue across different countries.
* Understand customer purchasing behaviour.
* Support data-driven business decisions.

## TOOLS AND TECHNOLOGIES

* Microsoft Power BI Desktop
* Power Query
* Data Analysis Expressions (DAX)
* Interactive data visualisation
* Business intelligence and reporting

## DATASET DESCRIPTION

The project uses a single online retail transactional dataset containing historical sales records from 2009 to 2011.

The dataset is represented in Power BI by the Retail\_Transactions table.

The main data fields include:

* Invoice
* StockCode
* Description
* Quantity
* InvoiceDate
* Price
* Customer ID
* Country
* Sales\_Amount

## DATA PREPARATION

The retail transaction data was imported into Power BI and organised into a single analytical table.

Sales amounts, transaction dates, product descriptions, customer identifiers and geographical information were used to support the analysis.

Positive quantities, positive prices and non-cancelled invoices were used when calculating valid orders and average order value.

## DAX MEASURES

The following five DAX measures were developed:

### 1\. Net Revenue

Calculates the total recorded sales amount.

Net Revenue = SUM(Retail\_Transactions\[Sales\_Amount])

### 2\. Total Orders

Calculates the distinct number of valid invoices, excluding cancelled invoices and transactions with non-positive quantities or prices.

### 3\. Total Customers

Calculates the distinct number of non-blank customer identifiers.

### 4\. Average Order Value

Calculates the total value of valid sales divided by the total number of valid orders.

### 5\. Customer Rank

Uses the RANKX function to rank customers according to net revenue in descending order, excluding blank customer identifiers from the ranking population.

## KEY PERFORMANCE INDICATORS

The dashboard displays the following results:

|Key Performance Indicator|Result|
|-|-:|
|Net Revenue|£19.29 million|
|Total Orders|40,077|
|Total Customers|Approximately 6,000|
|Average Order Value|£523.31|

Total Orders was checked using the Power BI Show as a table feature. Other figures are reported as displayed on the dashboard and require independent numerical reconciliation.

## DASHBOARD VISUALISATIONS

The dashboard contains four principal analytical visualisations:

### 1\. Monthly Revenue Analysis

A line chart designed to illustrate revenue performance over time and identify seasonal patterns and fluctuations.

### 2\. Product Revenue Analysis

A horizontal bar chart displaying leading products according to net revenue.

### 3\. Country Revenue Analysis

A horizontal bar chart comparing revenue across geographical markets.

### 4\. Top 10 Customers by Net Revenue

A horizontal bar chart identifying the highest-revenue customers and supporting customer value analysis.

## INTERACTIVE FEATURES

The dashboard includes two interactive slicers:

* Country slicer
* InvoiceDate slicer

These features allow users to explore retail performance by geographical market and transaction period.

## KEY BUSINESS INSIGHTS

* The dashboard reports approximately £19.29 million in net revenue.
* A total of 40,077 valid orders is recorded.
* The displayed average order value is £523.31.
* The United Kingdom is the dominant revenue-generating market.
* Regency Cakestand 3 Tier is the highest-revenue product displayed.
* Customer ID 18102 is the highest-revenue customer displayed, followed by Customer ID 14646.
* Earlier full-period revenue visualisations showed significant fluctuations and seasonal revenue peaks.
* Revenue concentration among leading customers and geographical markets presents opportunities for targeted business strategies.

## BUSINESS RECOMMENDATIONS

* Prioritise customer retention strategies for high-value customers.
* Maintain sufficient inventory levels for leading products.
* Investigate seasonal demand to improve inventory planning.
* Develop targeted marketing campaigns for high-performing geographical markets.
* Explore opportunities to increase international sales.
* Monitor average order value and customer purchasing behaviour.
* Reduce excessive dependence on individual customers and geographical markets.

## SKILLS DEMONSTRATED

* Power BI dashboard development
* Single-table data analysis
* Data preparation
* DAX measure development
* KPI reporting
* Customer ranking
* Product performance analysis
* Geographical revenue analysis
* Interactive dashboard design
* Business intelligence interpretation
* Data-driven decision-making

## LIMITATIONS

* The dataset contains historical retail transactions and does not represent current market conditions.
* Customer counts and net revenue are displayed using rounded dashboard values.
* Net revenue and average order value use different transaction inclusion criteria.
* Independent numerical validation of all KPI results remains outstanding.
* The saved monthly revenue chart currently displays March 2011 only. Its full-period view requires restoration.
* The analysis does not include predictive forecasting or machine learning.
* This project uses a single transactional table rather than a multi-table relational data model.

## CONCLUSION

The Online Retail Sales and Customer Analysis Dashboard demonstrates the application of Microsoft Power BI to retail business intelligence.

Through DAX measures, interactive visualisations, customer ranking and key performance indicators, the project provides insights into sales performance, product profitability proxies based on revenue, customer value and geographical revenue distribution.

The project demonstrates practical skills in transforming transactional data into an interactive business intelligence report that supports informed business decisions.

## PROJECT FILE

Online Retail Sales and Customer Analysis Dashboard.pbix

## PORTFOLIO CLASSIFICATION

Power BI – One-File Analysis

Postgraduate Diploma in Data Analytics

SkillVersed – PGDA0326

## PROJECT STATUS

Dashboard construction and formatting completed.

README documentation prepared.

Monthly revenue chart restored successfully.



DAX query executed successfully on 29 November 2026.



\- Net Revenue: £19,287,250.57

\- Total Orders: 40,077

\- Total Customers: 5,942

\- Average Order Value: £523.31



Dashboard construction and formatting completed. Average Order Value requires further validation because net revenue divided by total orders gives a different result.

