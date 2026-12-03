# End-to-End Telecommunications Customer Churn Prediction and Retention Intelligence System

## Project Category
Capstone Project – Data Analytics Portfolio (PGDA0326)

## Project Overview
This Capstone project integrates data preparation, SQL database analysis, supervised machine learning, customer risk segmentation, Excel reporting, visualisation and business retention strategy into a comprehensive analytical workflow.

The objective is to investigate historical telecommunications customer churn, evaluate a predictive model and identify opportunities for targeted customer retention interventions.

## Dataset
IBM Telco Customer Churn Dataset.

Source:
https://github.com/IBM/telco-customer-churn-on-icp4d

Total customer records: 7,043.

## Tools and Technologies
- Python
- Pandas
- NumPy
- SQLite
- SQL
- Scikit-learn
- Matplotlib
- Microsoft Excel
- Streamlit
- GitHub
- Spyder IDE

## Business Objectives
- Identify historical customer churn patterns.
- Analyse customer contract, internet service, payment method and tenure performance.
- Develop and evaluate a supervised machine learning model.
- Classify customers according to estimated churn risk.
- Develop evidence-based customer retention recommendations.
- Estimate potential financial benefits through hypothetical retention scenarios.

## Data Preparation
- Dataset acquisition and inspection.
- Customer identifier uniqueness verification.
- Missing value assessment.
- Numerical data conversion.
- Categorical feature encoding.
- Numerical feature scaling.
- Missing value imputation within the machine learning pipeline.
- Stratified training and testing data separation.

## SQL Integration
A SQLite database was generated to support customer analysis.

SQL queries investigate:
- Contract performance.
- Internet service performance.
- Payment method performance.
- Customer tenure.
- Customer risk classification.
- Retention prioritisation.

SQL results are exported for further analysis and reporting.

## Historical Business KPIs

| Indicator | Result |
|---|---:|
| Total Customers | 7,043 |
| Customers Churned | 1,869 |
| Customers Retained | 5,174 |
| Churn Rate | 26.54% |
| Retention Rate | 73.46% |
| Average Monthly Charge | $64.76 |
| Churned Customers' Monthly Charges | $139,130.85 |

## Machine Learning Methodology
Logistic Regression was selected as the supervised binary classification model.

A majority-class DummyClassifier was used as the baseline for comparison.

The dataset was divided into approximately 80% training data and 20% testing data using stratified sampling and random state 42.

Customer identifiers and target variables were excluded from the predictive features.

Preprocessing was incorporated into the machine learning pipeline and fitted using the training data.

## Machine Learning Results

| Performance Metric | Result |
|---|---:|
| Training Records | 5,634 |
| Testing Records | 1,409 |
| Baseline Accuracy | 73.46% |
| Model Accuracy | 80.55% |
| Precision | 65.72% |
| Recall | 55.88% |
| F1 Score | 60.40% |
| ROC-AUC | 0.841861 |

The Logistic Regression model improved classification accuracy by approximately 7.10 percentage points compared with the majority-class baseline.

The recall of 55.88% indicates that approximately 44.12% of actual churn cases in the test set were not identified by the default classification threshold.

Further model optimisation and threshold evaluation may improve retention targeting.

## Customer Risk Segmentation

| Risk Category | Customers | Average Estimated Risk | Monthly Charges |
|---|---:|---:|---:|
| Low | 866 | 9.45% | $48,565.85 |
| Medium | 334 | 45.04% | $24,683.50 |
| High | 209 | 69.44% | $17,051.85 |
| Total | 1,409 | - | $90,301.20 |

Risk classifications were generated using the held-out historical testing dataset.

The risk thresholds are illustrative:
- Low: probability up to 30%.
- Medium: probability above 30% and up to 60%.
- High: probability above 60%.

These classifications are not live predictions or independently calibrated estimates of future customer behaviour.

## Business Recommendations
- Prioritise appropriate retention interventions for high-risk customers.
- Conduct proactive satisfaction reviews for medium-risk customers.
- Maintain customer engagement for low-risk customers.
- Review month-to-month contract arrangements.
- Strengthen customer onboarding.
- Investigate service quality and payment experiences.
- Evaluate retention campaigns through controlled pilot programmes.

## Projected Business Impact

| Retention Scenario | Estimated Customers Retained | Potential Monthly Revenue Preserved |
|---|---:|---:|
| 5% | 93 | $6,956.54 |
| 10% | 187 | $13,913.09 |
| 15% | 280 | $20,869.63 |

Under the hypothetical 10% retention scenario, potential annualised revenue preserved is approximately $166,957.02.

These scenarios are based on historical monthly charges and assume representative customer charges and continued retention.

They are hypothetical projections, not achieved results or guaranteed forecasts. Implementation costs and customer incentives are excluded.

## Numerical Validation
All 18 automated numerical validation checks passed during project execution.

Validation included:
- Historical customer count reconciliation.
- Churned and retained customer reconciliation.
- Historical churn rate verification.
- Monthly charge reconciliation.
- Customer identifier uniqueness.
- SQL segment reconciliation.
- Training and testing record reconciliation.
- Training and testing separation.
- Confusion matrix reconciliation.
- Prediction probability range.
- Customer risk classification reconciliation.
- Target variable exclusion.

Additional risk classification reconciliation:

866 + 334 + 209 = 1,409 testing records.

Final automated validation result: 18/18 PASSED.

## Visualisation Outputs
- Customer_Churn.png
- Contract_Churn.png
- Confusion_Matrix.png
- ROC_Curve.png
- Customer_Risk_Levels.png

## Project Deliverables
- Capstone_Customer_Churn_Prediction.py
- Capstone_Customer_Churn.db
- Capstone_SQL_Queries.sql
- Capstone_Analytics_Report.xlsx
- Model_Performance.csv
- Customer_Risk_Predictions.csv
- Priority_Retention_Customers.csv
- Numerical_Validation.csv
- Business_KPIs.csv
- Business_Scenarios.csv
- Risk_Summary.csv
- SQL analytical results
- Five analytical visualisations
- Capstone_Project_Summary.txt
- README_Capstone_Customer_Churn.md

## Supporting Live Dashboard
https://pgda0326-data-analytics-portfolio-aubjthc5z2chekljmbnw6m.streamlit.app/

The existing Streamlit dashboard supports historical descriptive customer churn analysis. The new predictive model operates separately within the Capstone Python workflow.

## Reused and Newly Developed Components

Reused components:
- IBM Telco Customer Churn dataset.
- Existing descriptive Streamlit dashboard.
- Previous customer retention business analysis.

Newly developed components:
- Integrated Python analytical workflow.
- SQLite database and SQL queries.
- Logistic Regression predictive model.
- Baseline model comparison.
- Held-out model evaluation.
- Customer risk segmentation.
- Retention prioritisation.
- Integrated Excel reporting.
- Automated numerical validation.
- Predictive model visualisations.

## Reproduction Instructions
Install the required Python libraries:

    pip install pandas numpy matplotlib scikit-learn openpyxl

Execute the Python script:

    python Capstone_Customer_Churn_Prediction.py

The script automatically generates a Capstone_Churn_Results folder containing the analytical outputs.

Internet access is required for the initial dataset acquisition unless the cached dataset is already available.

## Limitations
- The dataset represents historical customer information.
- Observed associations do not establish causation.
- The model was evaluated using one stratified train-test split.
- Risk thresholds require further business validation.
- Model recall indicates that some churn cases remain undetected.
- Historical test-set predictions are not live customer forecasts.
- Retention prioritisation is a retrospective demonstration.
- Financial scenarios exclude implementation costs.
- The existing Streamlit dashboard does not display the new predictive model.

## AI-Assisted Development
ChatGPT assisted with Python and SQL code generation, machine learning workflow design, analytical interpretation and documentation.

The generated code was executed in Spyder, and the actual console results were reviewed.

All 18 automated numerical checks passed during the observed execution. No execution errors were observed during the initial run.

The reported machine learning metrics and customer risk classifications were obtained from the executed program rather than assumed results.

## Conclusion
This Capstone project demonstrates an integrated approach to data analytics, SQL database analysis, supervised machine learning, business intelligence reporting and customer retention strategy.

The model achieved 80.55% accuracy and a ROC-AUC of approximately 0.8419, outperforming the majority-class baseline.

The project provides a foundation for further predictive analytics development and evidence-based customer retention planning.

Analytical development: Completed.

Numerical validation: 18/18 PASSED.

Developed: December 2026.