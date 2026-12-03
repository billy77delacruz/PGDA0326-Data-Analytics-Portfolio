# Airline Passenger Satisfaction Analysis

## 1. Project Information

- Portfolio: Data Analysis with Python
- Project Number: 3
- Category: One-File Analysis
- Development Date: 1 December 2026
- Programming Language: Python
- Development Environment: Spyder
- Dataset: airline_passenger_satisfaction.csv

## 2. Project Overview

This project presents a comprehensive analysis of airline passenger satisfaction, customer experience, travel preferences, service quality and flight delays using Python.

The project transforms passenger-level data into structured analytical reports, statistical summaries, visualisations and actionable business recommendations.

The analysis supports evidence-informed decision-making within the airline and aviation industry.

## 3. Business Problem

Airlines operate in a competitive environment where passenger satisfaction, service quality and operational efficiency influence customer experience and retention.

Understanding the factors associated with passenger satisfaction can help airline management identify service improvement opportunities and prioritise operational investments.

## 4. Project Objectives

- Evaluate overall passenger satisfaction.
- Identify data quality issues.
- Analyse satisfaction across travel classes.
- Compare customer and travel types.
- Investigate passenger age groups.
- Evaluate departure and arrival delays.
- Analyse airline service ratings.
- Identify service characteristics associated with satisfaction.
- Generate analytical reports and visualisations.
- Perform numerical validation.
- Develop business recommendations.

## 5. Technologies Used

- Python
- Spyder IDE
- Pandas
- NumPy
- Matplotlib
- Pathlib
- CSV file processing
- Exploratory data analysis
- Descriptive statistics
- Correlation analysis
- Data visualisation
- Automated numerical validation

## 6. Dataset Description

The project uses a single CSV dataset named airline_passenger_satisfaction.csv.

The original dataset contains:

- 129,880 passenger records.
- 24 data columns.

The dataset contains passenger demographics, travel information, flight delays, service quality ratings and passenger satisfaction classifications.

The original dataset provenance and representativeness have not been independently confirmed.

## 7. Dataset Variables

The original dataset contains the following 24 columns:

1. ID
2. Gender
3. Age
4. Customer Type
5. Type of Travel
6. Class
7. Flight Distance
8. Departure Delay
9. Arrival Delay
10. Departure and Arrival Time Convenience
11. Ease of Online Booking
12. Check-in Service
13. Online Boarding
14. Gate Location
15. On-board Service
16. Seat Comfort
17. Leg Room Service
18. Cleanliness
19. Food and Drink
20. In-flight Service
21. In-flight Wifi Service
22. In-flight Entertainment
23. Baggage Handling
24. Satisfaction

## 8. Data Quality Assessment

The Python script performs data quality assessment before conducting the analytical procedures.

The assessment includes:

- Dataset dimensions.
- Data types.
- Missing values.
- Unique values.
- Exact duplicate records.
- Required column verification.
- Numerical data conversion.
- Satisfaction category standardisation.

The data quality results are exported to a dedicated CSV report.

## 9. Data Cleaning

The implemented data cleaning procedures include:

- Removing exact duplicate records.
- Standardising column names.
- Converting numerical variables to appropriate data types.
- Standardising passenger satisfaction categories.
- Identifying records with missing passenger IDs.
- Identifying invalid satisfaction classifications.
- Replacing invalid numerical values with missing values.
- Checking service ratings against the permitted analytical range.

Passengers with missing delay information are retained when their other required information is valid.

Missing delay values are excluded from the relevant delay averages rather than replaced with invented values.

Zero service ratings are retained because their original meaning has not been independently established.

## 10. Feature Engineering

Additional analytical variables were created to support passenger segmentation and performance analysis.

These include:

- Satisfied_Flag
- Age_Group
- Departure_Delay_Group

The satisfaction flag assigns a value of 1 to satisfied passengers and 0 to passengers classified as neutral or dissatisfied.

The age and departure delay groups support structured comparisons across passenger segments.

## 11. Key Performance Indicators

The following results were obtained from the completed Python analysis.

| Performance Indicator | Result |
|---|---:|
| Total passenger records | 129,880 |
| Satisfied passengers | 56,428 |
| Neutral or dissatisfied passengers | 73,452 |
| Satisfaction rate | 43.45% |
| Neutral or dissatisfied rate | 56.55% |
| Average departure delay | 14.71 minutes |
| Average arrival delay | 15.09 minutes |

The satisfaction percentages are rounded to two decimal places.

## 12. Passenger Satisfaction Analysis

The analysis identified 56,428 satisfied passengers and 73,452 passengers classified as neutral or dissatisfied.

The overall satisfaction rate was 43.45%.

The remaining 56.55% were classified as neutral or dissatisfied.

This indicates that the majority of passenger records fall within the combined neutral or dissatisfied category.

The combined category should not be interpreted as consisting exclusively of dissatisfied passengers.

## 13. Travel Class Analysis

The analysis compares passenger satisfaction across the available travel classes.

Business class achieved the highest satisfaction rate among the analysed travel classes.

This finding provides a basis for investigating differences in service delivery and passenger experience across travel classes.

Further analysis is required before attributing these differences exclusively to travel class.

## 14. Customer Type Analysis

The project examines passenger satisfaction across customer types.

The analytical reports include:

- Passenger counts.
- Satisfied passenger counts.
- Neutral or dissatisfied passenger counts.
- Satisfaction percentages.
- Average departure delays.
- Average arrival delays.

These comparisons support customer segmentation and customer experience analysis.

## 15. Type of Travel Analysis

The project compares satisfaction across the available travel purposes.

This analysis helps identify potential differences in passenger expectations and experiences.

The detailed results are available in the Travel_Type_Performance.csv report.

## 16. Passenger Age Analysis

Passenger records are grouped into the following analytical age categories:

- 18 and under.
- 19–30.
- 31–45.
- 46–60.
- Over 60.

The age group analysis supports comparisons of passenger satisfaction across different demographic segments.

Age group comparisons should not be interpreted as causal explanations of passenger satisfaction.

## 17. Flight Delay Analysis

The average departure delay was 14.71 minutes.

The average arrival delay was 15.09 minutes.

The script groups departure delays into the following categories:

- No delay.
- 1–15 minutes.
- 16–30 minutes.
- 31–60 minutes.
- Over 60 minutes.

The resulting analytical report supports comparisons between departure delay groups and passenger satisfaction.

Missing delay observations are excluded from the corresponding delay averages.

## 18. Airline Service Quality Analysis

The project evaluates 14 airline service quality variables.

The analysis calculates:

- Overall average service ratings.
- Average ratings among satisfied passengers.
- Average ratings among neutral or dissatisfied passengers.
- Differences between satisfaction groups.
- Zero rating counts.
- Valid rating counts.

The highest-rated service was In-flight Service.

The lowest-rated service was In-flight Wifi Service.

These findings identify potential areas for further investigation and service improvement.

## 19. Online Boarding Analysis

Online Boarding recorded the largest average service rating difference between satisfied and neutral or dissatisfied passengers.

Online Boarding also demonstrated the strongest absolute correlation with passenger satisfaction among the analysed service variables.

These findings suggest that online boarding deserves further investigation as part of the passenger experience improvement strategy.

However, correlation does not establish causation.

## 20. Descriptive Statistics

The Python script generates descriptive statistics for numerical variables.

The statistical report includes:

- Observation counts.
- Mean values.
- Standard deviations.
- Minimum values.
- First quartiles.
- Median values.
- Third quartiles.
- Maximum values.

The results are exported to Descriptive_Statistics.csv.

## 21. Correlation Analysis

The project calculates Pearson correlations between numerical variables and the binary passenger satisfaction indicator.

The correlation analysis supports identification of variables associated with passenger satisfaction.

The results are exported to:

- Correlation_Matrix.csv
- Satisfaction_Correlations.csv

Online Boarding was identified as the service variable with the strongest absolute correlation with satisfaction.

The analysis does not establish that any individual service directly causes passenger satisfaction.

## 22. Data Visualisations

Eight analytical visualisations were generated and confirmed present in the output folder.

1. 01_Satisfaction_Distribution.png
2. 02_Satisfaction_by_Class.png
3. 03_Satisfaction_by_Customer_Type.png
4. 04_Satisfaction_by_Travel_Type.png
5. 05_Satisfaction_by_Age_Group.png
6. 06_Service_Quality_Ratings.png
7. 07_Delay_and_Satisfaction.png
8. 08_Service_Rating_Comparison.png

The visualisations support interpretation of passenger satisfaction, customer segmentation, operational performance and service quality.

The presence of all eight image files was verified through File Explorer. Their individual visual contents have not been fully inspected.

## 23. Numerical Validation

The Python script contains automated numerical validation procedures.

These include:

- Original and cleaned record reconciliation.
- Satisfaction category count reconciliation.
- Satisfaction percentage reconciliation.
- Passenger segment count reconciliation.
- Satisfaction count consistency across segments.
- Percentage range validation.

The script reached its final successful completion message after the implemented validation section.

### Independent Passenger Count Reconciliation

56,428 + 73,452 = 129,880 passengers.

### Satisfaction Rate Verification

Satisfaction Rate = (56,428 / 129,880) × 100

Result = 43.45%

### Neutral or Dissatisfied Rate Verification

Neutral or Dissatisfied Rate = (73,452 / 129,880) × 100

Result = 56.55%

### Percentage Reconciliation

43.45% + 56.55% = 100.00%

The independently reconciled figures agree with the reported analytical results.

## 24. Key Business Findings

- The dataset contains 129,880 passenger records.
- A total of 56,428 passengers were satisfied.
- A total of 73,452 passengers were neutral or dissatisfied.
- The overall satisfaction rate was 43.45%.
- Business class achieved the highest satisfaction rate.
- In-flight Service was the highest-rated service.
- In-flight Wifi Service was the lowest-rated service.
- Online Boarding recorded the largest service rating gap between satisfaction groups.
- Online Boarding demonstrated the strongest absolute service correlation with satisfaction.
- Average departure delay was 14.71 minutes.
- Average arrival delay was 15.09 minutes.

## 25. Business Recommendations

1. Investigate improvements to in-flight Wi-Fi service.
2. Review the online boarding experience.
3. Investigate service quality differences across travel classes.
4. Monitor departure and arrival delays.
5. Evaluate customer experience across travel purposes.
6. Prioritise service improvements using passenger segment sizes and operational costs.
7. Investigate the original meaning of zero service ratings.
8. Maintain consistent standards for highly rated services.
9. Conduct further research before making causal conclusions.
10. Monitor passenger satisfaction indicators following service improvements.

These recommendations represent potential business improvement opportunities rather than guaranteed outcomes.

## 26. Exported Analytical Reports

The project automatically generates a dedicated output folder named:

Python_Airline_Analysis_Results

The folder contains the following 14 CSV files:

- Age_Group_Performance.csv
- Class_Performance.csv
- Cleaned_Airline_Data.csv
- Correlation_Matrix.csv
- Customer_Type_Performance.csv
- Data_Quality_Report.csv
- Delay_Performance.csv
- Descriptive_Statistics.csv
- KPI_Summary.csv
- Rejected_Records.csv
- Satisfaction_Correlations.csv
- Satisfaction_Summary.csv
- Service_Quality_Analysis.csv
- Travel_Type_Performance.csv

The project also generates:

- Eight PNG visualisations.
- Business_Insights.txt.

A total of 23 analytical output files were confirmed present in File Explorer.

## 27. Project File Structure

The principal project deliverables are:

- Airline_Passenger_Satisfaction_Analysis.py
- airline_passenger_satisfaction.csv
- README_Airline_Passenger_Satisfaction_Analysis.md
- Python_Airline_Analysis_Results folder

The original dataset is currently available in the Downloads directory on the development computer.

For a portable project submission, the source CSV should be placed alongside the Python script, subject to dataset redistribution permissions.

## 28. How to Run the Project

1. Install Python.
2. Install Pandas, NumPy and Matplotlib.
3. Place the source CSV dataset alongside the Python script.
4. Open Airline_Passenger_Satisfaction_Analysis.py in Spyder.
5. Run the complete Python script.
6. Review the analytical results displayed in the console.
7. Review the numerical validation results.
8. Open the Python_Airline_Analysis_Results folder.
9. Review the exported analytical reports and visualisations.

The script also searches the Downloads directory when the source CSV is not available alongside the Python script.

## 29. Skills Demonstrated

- Python programming.
- Pandas data manipulation.
- NumPy numerical processing.
- CSV data ingestion.
- Data quality assessment.
- Data cleaning.
- Feature engineering.
- Exploratory data analysis.
- Descriptive statistics.
- Customer segmentation.
- KPI development.
- Correlation analysis.
- Matplotlib visualisation.
- Automated numerical validation.
- Analytical report generation.
- Business interpretation.
- Technical documentation.

## 30. AI-Assisted Development Disclosure

AI assistance supported the development of the Python analytical script and project documentation.

The script was executed in Spyder on the development computer.

The displayed numerical results were reviewed, passenger counts and satisfaction percentages were independently reconciled, and the presence of all 23 exported files was confirmed.

This project is classified as a One-File Analysis project within the portfolio.

## 31. Project Limitations

- Dataset provenance has not been independently confirmed.
- Dataset representativeness has not been established.
- Missing delay values may affect delay-related analysis.
- The original meaning of zero service ratings remains unconfirmed.
- The neutral and dissatisfied categories are combined.
- Correlation does not establish causation.
- Individual exported files have not been fully audited.
- The analysis is descriptive rather than predictive.
- Business recommendations require further operational assessment before implementation.

## 32. Future Improvements

Potential future developments include:

- Interactive passenger satisfaction dashboards.
- Advanced statistical hypothesis testing.
- Multivariate analysis.
- Passenger satisfaction prediction.
- Machine learning classification.
- Customer experience segmentation.
- Additional data quality testing.
- Analysis of service improvement costs.
- Longitudinal passenger satisfaction monitoring.

## 33. Conclusion

The Airline Passenger Satisfaction Analysis project demonstrates the practical application of Python to aviation industry data analysis.

The project successfully analysed 129,880 passenger records and identified an overall satisfaction rate of 43.45%.

Business class achieved the highest satisfaction rate, while In-flight Service achieved the highest average service rating.

In-flight Wifi Service was identified as the lowest-rated service.

Online Boarding demonstrated the largest service rating gap and strongest absolute service correlation with passenger satisfaction.

The analytical workflow generated 23 output files, including eight visualisations, 14 CSV files and one business insights report.

The project provides a structured foundation for passenger experience monitoring and evidence-informed service improvement.

## 34. Project Status

Python script development, data preparation, exploratory data analysis, KPI calculations, visualisation generation, implemented numerical validation and analytical report exports have been completed.

The Python console displayed PROJECT ANALYSIS COMPLETED SUCCESSFULLY.

All 23 expected output files were confirmed present.

Passenger counts and satisfaction percentages were independently reconciled.

This project represents the third One-File Analysis project within the Data Analysis with Python portfolio.

Final portfolio packaging, source dataset redistribution checks and academic submission remain outstanding.