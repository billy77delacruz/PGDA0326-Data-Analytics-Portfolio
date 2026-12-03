# Hotel Booking and Cancellation Data Modelling Analysis

## 1. Project Information

- Portfolio: Data Analysis with Python
- Project Number: 4
- Category: Multi-Table Data Modelling
- Development Date: 1 December 2026
- Programming Language: Python
- Development Environment: Spyder
- Libraries: Pandas, NumPy, Matplotlib and Pathlib

## 2. Project Overview

This project demonstrates the practical application of Python to multi-table data modelling, hotel booking performance analysis, cancellation monitoring and business intelligence reporting.

The project integrates three separate datasets into a unified analytical model using validated many-to-one relationships.

## 3. Business Problem

Hotel organisations need to understand booking demand, cancellation behaviour, room performance, booking channels and potential booking value to improve operational planning and commercial performance.

## 4. Project Objectives

- Integrate multiple related datasets.
- Establish reliable table relationships.
- Identify and resolve data quality issues.
- Calculate hotel booking performance indicators.
- Analyse cancellation patterns.
- Evaluate booking channels and room categories.
- Generate analytical visualisations.
- Produce reproducible reports and business recommendations.

## 5. Source Datasets

| Dataset | Records | Columns |
|---|---:|---:|
| Fact_Bookings.csv | 6,479 | 10 |
| Dim_Hotel.csv | 6 | 6 |
| Dim_Date.csv | 181 | 7 |

The project reuses existing datasets. Original dataset provenance and redistribution permissions require confirmation before public publication.

## 6. Fact Table

Fact_Bookings contains individual booking transactions.

Fields:

- Booking_ID
- Booking_Date
- Checkin_Date
- Hotel_ID
- Room_Type
- Channel
- Nights
- Rooms
- Rate_Per_Night
- Status

The analytical grain is one record per booking.

## 7. Hotel Dimension

Dim_Hotel contains descriptive information about six hotels.

Fields:

- Hotel_ID
- Hotel_Name
- City
- Hotel_Type
- Star_Rating
- Total_Rooms

Hotel_ID is the primary relationship key.

## 8. Calendar Dimension

Dim_Date contains calendar attributes used for time-based analysis.

Fields:

- Date
- Year
- Month_Num
- Month_Name
- Quarter
- Weekday
- Is_Weekend

Date is the primary relationship key.

## 9. Data Model Architecture

The project implements a star-schema-style analytical model consisting of one fact table and two dimension tables.

Relationship 1:

Dim_Hotel.Hotel_ID (One) → Fact_Bookings.Hotel_ID (Many)

Relationship 2:

Dim_Date.Date (One) → Fact_Bookings.Booking_Date (Many)

Both relationships are implemented using Pandas left joins with many-to-one cardinality validation.

Booking_Date is the primary calendar relationship. Checkin_Date is used for lead-time analysis.

## 10. Data Cleaning

The analytical workflow includes:

- Column name standardisation.
- Duplicate record identification.
- Missing value assessment.
- Text field standardisation.
- Date conversion.
- Numerical data conversion.
- Booking status normalisation.
- Invalid record identification.
- Primary key uniqueness validation.

Rejected records are exported separately for transparency.

## 11. Initial Relationship Validation

The first execution identified a calendar coverage problem.

| Relationship | Matched | Unmatched |
|---|---:|---:|
| Hotel relationship | 6,479 | 0 |
| Calendar relationship | 5,449 | 1,030 |

The hotel relationship was fully matched.

However, 1,030 bookings could not be matched to the original calendar dimension.

## 12. Root Cause Investigation

The booking date range was:

4 November 2024 to 30 June 2025.

The original calendar date range was:

1 January 2025 to 30 June 2025.

The calendar dimension did not cover the earliest booking dates.

Approximately 15.90% of booking records were initially affected.

## 13. Calendar Dimension Correction

A Python correction was implemented to extend the calendar dimension across the complete booking date range.

The correction generated missing calendar dates and their associated year, month, quarter, weekday and weekend classifications.

The expected calendar expansion was:

- Original calendar records: 181
- Additional calendar dates: 58
- Extended calendar records: 239

The corrected calendar was exported as Extended_Dim_Date.csv.

The original source CSV files were preserved.

## 14. Final Relationship Validation

Following the correction, the analytical script was executed again.

The console displayed:

ALL DIMENSION RELATIONSHIPS MATCHED

| Relationship | Matched | Unmatched |
|---|---:|---:|
| Hotel relationship | 6,479 | 0 |
| Calendar relationship | 6,479 | 0 |

The original 1,030 unmatched booking records were successfully resolved without deleting booking transactions.

## 15. Key Performance Indicators

| Metric | Result |
|---|---:|
| Total bookings | 6,479 |
| Completed bookings | 5,739 |
| Cancelled bookings | 740 |
| Completion percentage | 88.58% |
| Cancellation percentage | 11.42% |
| Hotels | 6 |
| Unmatched hotel records | 0 |
| Unmatched calendar records | 0 |

## 16. Numerical Reconciliation

Completed bookings plus cancelled bookings:

5,739 + 740 = 6,479

Cancellation rate:

740 / 6,479 × 100 = approximately 11.42%

Completion rate:

5,739 / 6,479 × 100 = approximately 88.58%

The booking counts and reported percentages reconcile correctly.

The implemented script also validates record preservation, primary key uniqueness, relationship matching, booking value reconciliation and analytical segment totals.

## 17. Feature Engineering

Additional analytical fields include:

- Cancelled_Flag
- Room_Nights
- Booking_Value
- Cancelled_Booking_Value
- Non_Cancelled_Booking_Value
- Lead_Time_Days
- Booking_Month
- Lead_Time_Group

Booking value is calculated as:

Rooms × Nights × Rate_Per_Night

Lead time is calculated as the difference between check-in date and booking date.

## 18. Analytical Coverage

The project analyses:

- Booking status distribution.
- Hotel performance.
- City performance.
- Hotel type performance.
- Room type performance.
- Booking channel performance.
- Monthly booking trends.
- Quarterly performance.
- Weekday and weekend performance.
- Booking lead time.
- Cancellation rates.
- Booking value composition.
- Descriptive statistics.
- Numerical correlations.

## 19. Analytical Visualisations

Ten visualisations were generated:

1. Booking Status Distribution
2. Total Bookings by Hotel
3. Cancellation Rate by Hotel
4. Booking Value by City
5. Monthly Booking Trends
6. Channel Cancellation Rate
7. Room Type Performance
8. Lead Time and Cancellation
9. Weekday and Weekend Bookings
10. Hotel Booking Value Composition

## 20. Exported CSV Reports

The following 20 CSV files were generated:

- Booking_Status_Summary.csv
- Channel_Performance.csv
- City_Performance.csv
- Correlation_Matrix.csv
- Data_Quality_Report.csv
- Descriptive_Statistics.csv
- Extended_Dim_Date.csv
- Hotel_Performance.csv
- Hotel_Type_Performance.csv
- Integrated_Hotel_Data_Model.csv
- KPI_Summary.csv
- Lead_Time_Performance.csv
- Monthly_Performance.csv
- Quarterly_Performance.csv
- Rejected_Records.csv
- Relationship_Validation.csv
- Room_Type_Performance.csv
- Unmatched_Relationship_Records.csv
- Weekday_Performance.csv
- Weekend_Performance.csv

## 21. Documentation Reports

Two additional text reports were generated:

- Business_Insights.txt
- Data_Model_Documentation.txt

These describe the analytical findings, model architecture, business recommendations and limitations.

## 22. Output Verification

The results folder was opened in Windows File Explorer.

A total of 32 output files were confirmed present:

- 10 PNG visualisations.
- 20 CSV analytical files.
- 2 text documentation reports.

Individual contents of all exported files have not been independently inspected.

## 23. Business Findings

The analysis established an overall cancellation rate of approximately 11.42%.

The remaining 88.58% of booking records were classified as completed.

The initial calendar mismatch demonstrated the importance of validating dimension coverage before interpreting time-based analytical results.

Correcting the calendar enabled all booking records to participate in the intended date relationship.

## 24. Business Recommendations

- Monitor cancellation rates by hotel and booking channel.
- Investigate segments with elevated cancellation rates.
- Consider booking volumes when comparing cancellation percentages.
- Monitor monthly demand patterns.
- Evaluate room category performance.
- Investigate associations between booking lead time and cancellations.
- Review booking conditions and cancellation policies.
- Reconcile calculated booking values against actual payment records.
- Maintain complete calendar dimension coverage.
- Perform relationship validation whenever new records are introduced.

## 25. Analytical Limitations

Calculated booking value does not necessarily represent realised revenue.

Cancelled booking value does not necessarily represent actual financial losses.

Currency has not been independently confirmed.

Occupancy calculations require additional information about actual occupied rooms and available room nights.

Calendar analysis uses booking dates rather than actual stay dates.

Correlation does not establish causation.

Dataset provenance and redistribution permissions require confirmation.

## 26. AI-Assisted Development

ChatGPT was used to assist with Python script development, analytical planning, troubleshooting and documentation.

The initial execution revealed an incomplete calendar relationship.

The issue was investigated using the actual booking and calendar date ranges. A targeted calendar extension was inserted into the script and the analysis was executed again.

The corrected execution confirmed that all dimension relationships matched.

This demonstrates the importance of human-supervised AI-assisted development and numerical verification.

## 27. Project Files

Main Python script:

Hotel_Booking_Data_Modelling_Analysis.py

Source datasets:

- Fact_Bookings.csv
- Dim_Hotel.csv
- Dim_Date.csv

Output folder:

Python_Hotel_Modelling_Results

Documentation:

README_Hotel_Booking_Data_Modelling_Analysis.md

## 28. Instructions for Execution

1. Install Python with Pandas, NumPy and Matplotlib.
2. Place the three source CSV files in the same directory as the Python script.
3. Open the Python script in Spyder.
4. Execute the complete script.
5. Review the numerical validation messages.
6. Confirm that all dimension relationships match.
7. Open the generated results folder.
8. Review the analytical reports and visualisations.

The script automatically creates the output directory.

## 29. Conclusion

The Hotel Booking and Cancellation Data Modelling Analysis project demonstrates practical Python-based multi-table integration, data cleaning, relationship validation, exploratory data analysis and business intelligence reporting.

The project successfully analysed 6,479 booking records and identified 740 cancellations, representing an overall cancellation rate of approximately 11.42%.

A calendar dimension coverage issue affecting 1,030 booking records was identified and successfully corrected.

The final analytical execution confirmed that all dimension relationships matched.

A total of 32 analytical output files were generated and confirmed present.

## 30. Project Status

Python script development, multi-table integration, calendar dimension correction, implemented numerical validation, analytical execution and output generation have been completed.

The Python console displayed:

ALL DIMENSION RELATIONSHIPS MATCHED

PROJECT ANALYSIS COMPLETED SUCCESSFULLY

This project represents the first Multi-Table Data Modelling project and the fourth overall project within the Data Analysis with Python portfolio.

Final portfolio packaging, dataset redistribution checks and academic submission remain outstanding.