# AI-Infused Customer Order and Data Quality Analysis

## 1. Project Information

- Portfolio: Data Analysis with Python
- Project Number: 6
- Category: AI-Infused Analysis
- Development Date: 1 December 2026
- Programming Language: Python
- Development Environment: Spyder
- AI Tool: ChatGPT
- Libraries: Pandas, NumPy, Matplotlib, Pathlib, Decimal and Time

## 2. Project Overview

This project demonstrates the application of generative artificial intelligence to Python-based data cleaning, exploratory data analysis, numerical validation, business intelligence reporting and analytical visualisation.

ChatGPT assisted with analytical planning, code generation, validation procedures and technical documentation.

The generated Python script was executed in Spyder, and its numerical results and exported files were reviewed.

## 3. Business Problem

Inaccurate, incomplete and duplicated customer order records can produce misleading business performance indicators.

Organisations require reliable data preparation procedures before calculating order values, customer performance and cancellation rates.

This project investigates how AI-assisted analytical development can improve the efficiency and reliability of this process.

## 4. Project Objectives

- Inspect and understand the source dataset.
- Identify duplicate records.
- Assess missing values.
- Standardise categorical information.
- Validate numerical fields.
- Calculate reliable business performance indicators.
- Compare raw and cleaned analytical results.
- Independently verify numerical calculations.
- Generate analytical reports and visualisations.
- Document the AI-assisted development process.
- Assess development efficiency and limitations.

## 5. Source Dataset

Dataset filename:

Customer_Orders_Messy.csv

Original dataset dimensions:

- Records: 65
- Columns: 7
- Exact duplicate rows: 5

The dataset was available locally in the Documents folder.

Original dataset provenance, customer information privacy and redistribution permissions require confirmation before public publication.

## 6. Dataset Structure

| Column | Description |
|---|---|
| OrderID | Order identifier |
| CustomerFullName | Customer name |
| Region | Customer or order region |
| Category | Product category |
| Quantity | Recorded quantity |
| UnitPrice | Recorded unit price |
| Status | Order status |

## 7. Initial Data Inspection

AI-generated preliminary Python code was used to inspect:

- Dataset dimensions.
- Column names.
- Sample records.
- Missing values.
- Duplicate records.
- Data types.
- Order status frequencies.
- Numerical distributions.

The inspection confirmed five exact duplicate records.

## 8. Numerical Data Assessment

| Indicator | Result |
|---|---:|
| Minimum quantity | 1 |
| Maximum quantity | 20 |
| Minimum unit price | 299 |
| Maximum unit price | 4,999 |
| Original records | 65 |
| Exact duplicate records | 5 |
| Records after exact deduplication | 60 |

## 9. Data Cleaning Methodology

The Python workflow implements:

- Column name standardisation.
- Exact duplicate removal.
- Leading and trailing whitespace removal.
- Internal whitespace standardisation.
- Categorical capitalisation.
- Numerical data conversion.
- Invalid record identification.
- Missing categorical value handling.
- Repeated order identifier assessment.

The original source dataset is preserved.

## 10. Duplicate Record Management

Five exact duplicate records were identified.

The duplicate records were exported separately to:

Duplicate_Records.csv

The duplicate removal rate was:

5 ÷ 65 × 100 = 7.69%

Exact duplicate removal assumes identical records represent redundant entries.

Repeated order identifiers are reported separately rather than automatically removed because they could represent legitimate order lines.

## 11. Missing Value Management

Missing categorical values are represented using the label Unknown.

Records with missing essential order identifiers or invalid numerical fields are excluded from the cleaned analytical dataset.

Rejected records are exported separately.

Replacing missing categorical values with Unknown does not establish their original values.

## 12. Feature Engineering

The following analytical fields were generated:

- OrderValue
- IsCancelled
- IsCompleted
- IsShipped
- IsPending

Order value is calculated using:

OrderValue = Quantity × UnitPrice

Order value is not automatically classified as recognised revenue.

## 13. Key Performance Indicators

The analytical workflow calculates:

- Original record count.
- Duplicate record count.
- Duplicate rate.
- Rejected record count.
- Valid record count.
- Distinct order identifiers.
- Distinct known customer names.
- Total quantity.
- Total order value.
- Average record value.
- Completed records.
- Shipped records.
- Pending records.
- Cancelled records.
- Cancellation rate.
- Cancelled order value.
- Non-cancelled order value.

Detailed numerical results are available in KPI_Summary.csv.

## 14. Confirmed Numerical Results

| Indicator | Result |
|---|---:|
| Original records | 65 |
| Exact duplicates identified | 5 |
| Duplicate rate | 7.69% |
| Raw aggregation value | 1,069,581.00 |
| Validated order value | 1,030,615.00 |
| Independent calculation | 1,030,615.00 |
| Raw minus validated value | 38,966.00 |
| Numerical validation tests passed | 16/16 |
| Automated execution time | 3.75 seconds |

The raw aggregation value is reconciled by adding the confirmed difference to the validated order value.

Currency has not been independently confirmed.

## 15. Financial Impact of Data Cleaning

The raw aggregation produced an order value exceeding the validated result by 38,966.

Calculation:

1,069,581 − 1,030,615 = 38,966

Relative to the validated order value, the overstatement was approximately:

38,966 ÷ 1,030,615 × 100 = 3.78%

This demonstrates the importance of cleaning transactional data before reporting business performance.

The result represents an analytical overstatement rather than a confirmed financial loss.

## 16. Regional Performance Analysis

The project evaluates regional performance using:

- Record counts.
- Distinct order identifiers.
- Total quantity.
- Total order value.
- Average record value.
- Cancellation rates.

Results are exported to Regional_Performance.csv.

## 17. Category Performance Analysis

Product category performance is evaluated using recorded order values, quantities and cancellation indicators.

Results are exported to Category_Performance.csv.

## 18. Customer Performance Analysis

Customer performance is assessed using customer names, order values, quantities and order records.

Customer names are not assumed to be verified unique customer identifiers.

Results are exported to Customer_Performance.csv.

## 19. Order Status Analysis

The workflow analyses the distribution of order statuses and associated order values.

Cancellation rates are calculated at record level.

The analysis distinguishes cancelled, completed, shipped and pending records.

Other or unknown statuses remain represented in the analytical summaries.

Results are exported to Order_Status_Performance.csv.

## 20. Region and Category Matrix

A region-category matrix was generated using Pandas pivot table functionality.

The matrix summarises order values across regions and product categories.

Results are exported to Region_Category_Matrix.csv.

## 21. Descriptive Statistics

Descriptive statistics were generated for:

- Quantity.
- UnitPrice.
- OrderValue.

A correlation matrix was also generated.

Correlation does not establish causation.

## 22. AI-Assisted Development Approach

ChatGPT assisted with:

- Project topic selection.
- Dataset inspection code.
- Data cleaning methodology.
- Analytical script generation.
- KPI calculations.
- Numerical validation design.
- Visualisation development.
- Analytical reporting.
- Documentation preparation.

The student operated Spyder, executed the generated code, reviewed console results and confirmed the presence of exported analytical files.

## 23. Chronological AI Prompt Record

The following records document the development interaction in chronological order.

Quoted prompts are actual user messages. Descriptions of screenshot submissions and AI responses are summaries rather than invented verbatim prompts.

### Interaction 1 — Project Initiation

Actual user prompt:

"ok project 6 lets go"

AI response:

Proposed an AI-infused customer order and data quality analysis using the existing Customer_Orders_Messy.csv dataset.

### Interaction 2 — Development Environment

Actual user prompt:

"do I click the blank bond paper"

AI response:

Provided instructions for creating a new Python script in Spyder.

### Interaction 3 — Editor Preparation

Actual user prompt:

"in the left do control a then delete and on the left do control l"

AI response:

Clarified that Ctrl+A and Delete should be used in the new editor, while Ctrl+L should be used in the right-hand console.

### Interaction 4 — Dataset Inspection

User input:

Screenshot confirming that the editor and console were ready.

AI response:

Generated Python code to inspect the dataset structure, missing values, duplicate records and data types.

### Interaction 5 — Data Quality Assessment

User input:

Screenshots of the executed inspection results.

AI response:

Identified five exact duplicate records and generated supplementary inspection code for numerical ranges and order status frequencies.

### Interaction 6 — Complete Analytical Script

User input:

Screenshot confirming that the temporary inspection code had been removed.

AI response:

Generated the complete AI-assisted analytical script, including cleaning, KPI calculations, independent numerical verification, ten visualisations and output reports.

### Interaction 7 — Script Execution

User input:

Screenshots confirming that the script was saved and executed.

AI response:

Reviewed the successful execution message, confirmed the reported 16 passing validation tests and recorded the execution time.

### Interaction 8 — Output Verification

Actual user prompt:

"did I choose correct?"

AI response:

Confirmed the selected analytical results folder.

The user subsequently provided screenshots showing the 30 exported files.

### Interaction 9 — Documentation

Actual user prompt:

"you want me to click+"

AI response:

Guided the creation of a new Notepad tab for the final README.

The subsequent screenshot confirmed that the blank documentation tab was ready.

## 24. AI Errors, Review and Corrections

No runtime error was observed during the final analytical script execution.

However, an instructional ambiguity occurred when the editor and console keyboard shortcuts were being discussed.

The correct distinction was clarified:

- Ctrl+A and Delete apply to the new Python editor.
- Ctrl+L applies to the IPython console.

No analytical coding error was confirmed during the observed execution.

The project does not invent AI mistakes to satisfy documentation requirements.

Instead, a controlled analytical comparison was implemented to demonstrate a potential methodological error.

## 25. Controlled AI Method Comparison

An uncleaned aggregation method was deliberately evaluated against the validated cleaning approach.

| Method | Order Value |
|---|---:|
| Raw aggregation | 1,069,581.00 |
| Validated cleaned aggregation | 1,030,615.00 |
| Independent Decimal calculation | 1,030,615.00 |

The raw aggregation exceeded the validated result by 38,966.

This demonstrates how an apparently reasonable aggregation method can produce misleading results when duplicate records are not addressed.

The raw aggregation was a deliberately tested candidate method, not an actual observed AI coding failure.

## 26. Independent Numerical Verification

The primary calculation uses Pandas aggregation.

An alternative calculation uses Python iteration and the Decimal library.

Both methods produced the same total order value:

1,030,615.00

The alternative calculation verifies arithmetic consistency on the cleaned dataset.

It does not independently establish that every source record or cleaning assumption is correct.

## 27. Automated Validation Tests

The script implemented 16 numerical validation checks covering:

- Source record reconciliation.
- Expected duplicate count.
- Independent order value reconciliation.
- Independent quantity reconciliation.
- Independent cancellation count.
- Independent cancellation rate.
- Cancelled and non-cancelled value reconciliation.
- Region-category matrix reconciliation.
- Regional record reconciliation.
- Regional value reconciliation.
- Category record reconciliation.
- Category value reconciliation.
- Customer record reconciliation.
- Customer value reconciliation.
- Order status record reconciliation.
- Order status value reconciliation.

All 16 tests passed.

Results are exported to Numerical_Validation.csv.

## 28. AI-Assisted Development Time

The observed development session began at approximately 22:53 on 1 December 2026, based on the Spyder script creation timestamp.

Successful execution was recorded at approximately 23:02.

Output verification and README preparation continued at approximately 23:07.

The elapsed time from initial script creation to README preparation was approximately 14 minutes.

This is an observed development checkpoint, not the final total project duration.

Measured automated script execution time:

3.75 seconds.

## 29. Estimated Manual Development Comparison

A comparable manually developed workflow could reasonably require:

| Activity | Estimated Manual Time |
|---|---:|
| Dataset inspection | 15 minutes |
| Data cleaning development | 30 minutes |
| KPI and analytical calculations | 30 minutes |
| Numerical validation development | 30 minutes |
| Visualisation development | 45 minutes |
| Documentation and reporting | 30 minutes |
| Estimated total | 180 minutes |

This three-hour manual baseline is an illustrative planning estimate, not a measured manual development session.

The AI-assisted workflow reached successful execution and output verification substantially faster than this estimated baseline.

A definitive time-saving percentage cannot be established without the final AI-assisted development duration and a comparable measured manual workflow.

## 30. Analytical Visualisations

Ten PNG visualisations were generated:

1. Order Status
2. Order Value by Region
3. Order Value by Category
4. Top Customers
5. Regional Cancellation Rate
6. Quantity by Category
7. Data Cleaning Comparison
8. AI Method Comparison
9. Order Value Distribution
10. Region Category Matrix

## 31. Exported CSV Reports

The following 18 CSV files were generated:

- AI_Method_Comparison.csv
- Category_Performance.csv
- Cleaned_Customer_Orders.csv
- Correlation_Matrix.csv
- Customer_Performance.csv
- Data_Quality_After.csv
- Data_Quality_Before.csv
- Data_Quality_Comparison.csv
- Descriptive_Statistics.csv
- Duplicate_Records.csv
- Execution_Time.csv
- KPI_Summary.csv
- Numerical_Validation.csv
- Order_Status_Performance.csv
- Region_Category_Matrix.csv
- Regional_Performance.csv
- Rejected_Records.csv
- Repeated_Order_IDs.csv

## 32. Documentation Reports

Two additional text reports were generated:

- AI_Development_Documentation.txt
- Business_Insights.txt

These reports describe the AI-assisted workflow, analytical findings, recommendations and limitations.

## 33. Output Verification

Windows File Explorer confirmed the presence of 30 analytical output files.

| Output Type | Count |
|---|---:|
| PNG visualisations | 10 |
| CSV analytical reports | 18 |
| Text documentation reports | 2 |
| Total | 30 |

The individual contents of all exported files have not been independently inspected.

## 34. Business Recommendations

- Remove verified redundant records before calculating KPIs.
- Investigate repeated order identifiers.
- Monitor regional cancellation rates.
- Assess customer and product category concentration.
- Investigate missing categorical information.
- Preserve original datasets for audit purposes.
- Reconcile important numerical results using alternative methods.
- Confirm order status definitions before reporting revenue.
- Review AI-generated code before operational use.
- Maintain transparent documentation of analytical assumptions.

## 35. Analytical Limitations

The source dataset is relatively small.

Customer names are not verified unique identifiers.

Exact duplicate removal assumes identical rows are redundant.

Order value does not necessarily represent recognised revenue.

The currency has not been independently confirmed.

Missing categorical information cannot be recovered simply by assigning an Unknown label.

The numerical checks verify implemented calculations but cannot establish complete source data accuracy.

The manual development baseline is estimated rather than measured.

Dataset provenance, privacy considerations and redistribution permissions require confirmation.

## 36. Responsible Use of Artificial Intelligence

Artificial intelligence was used as a development assistant rather than an unquestioned source of analytical truth.

The workflow incorporated source inspection, numerical reconciliation and alternative calculations.

Actual observations were distinguished from estimates and deliberately tested methodological alternatives.

No fabricated AI errors, measured manual development times or unsupported financial claims are included.

Human review remains necessary before applying the analytical results to operational decisions.

## 37. Project Files

Main Python script:

AI_Customer_Order_Data_Quality_Analysis.py

Source dataset:

Customer_Orders_Messy.csv

Analytical output folder:

Python_AI_Customer_Order_Results

Project documentation:

README_AI_Customer_Order_Data_Quality_Analysis.md

## 38. Instructions for Execution

1. Install Python with Pandas, NumPy and Matplotlib.
2. Place the source CSV file in the same directory as the Python script.
3. Open the script in Spyder.
4. Execute the complete script.
5. Review the numerical validation results.
6. Confirm that all validation tests passed.
7. Open the generated analytical results folder.
8. Review the exported reports and visualisations.

The expected duplicate count of five is specific to the original dataset and should be reviewed if a different dataset is used.

## 39. Conclusion

The AI-Infused Customer Order and Data Quality Analysis project demonstrates practical AI-assisted Python development, data cleaning, exploratory analysis, numerical validation and business intelligence reporting.

The original dataset contained 65 records and five exact duplicate rows.

The validated order value was 1,030,615, which matched the alternative Decimal calculation.

The raw aggregation exceeded the validated result by 38,966, demonstrating the importance of appropriate data cleaning.

All 16 implemented numerical validation tests passed.

The analytical script completed in 3.75 seconds and generated 30 analytical output files.

The project demonstrates the potential efficiency benefits of AI-assisted analytical development while maintaining transparent validation and documentation practices.

## 40. Project Status

Python script development, data cleaning, analytical execution, implemented numerical validation and output generation have been completed.

The Python console displayed:

ALL NUMERICAL VALIDATION TESTS PASSED

PROJECT ANALYSIS COMPLETED SUCCESSFULLY

This project represents the AI-Infused Analysis requirement and the sixth overall project within the Data Analysis with Python portfolio.

The final development duration should be recorded after saving this README.

Final portfolio packaging, dataset privacy and redistribution checks, academic requirements review and submission remain outstanding.