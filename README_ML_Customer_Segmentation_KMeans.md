# Customer Segmentation Using K-Means Clustering

## 1. Project Information

- Portfolio: Machine Learning
- Project Number: 3 of 6
- Category: Unsupervised Learning
- Algorithm: K-Means Clustering
- Development Date: 2 December 2026
- Programming Language: Python
- Development Environment: Spyder and Anaconda
- Scikit-learn Version: 1.9.0
- Dataset Type: Simulated Retail Customer Data

## 2. Executive Summary

This project demonstrates the application of unsupervised machine learning to retail customer segmentation using K-Means clustering.

A reproducible simulated dataset containing 1,000 fictional customers was generated using five customer characteristics.

Nine candidate cluster sizes were evaluated using multiple internal clustering performance measurements.

Four clusters were selected based on the highest silhouette score.

The final model achieved a silhouette score of 0.6093, while the first two principal components explained 92.31% of the standardised feature variance.

All 22 implemented numerical validation tests passed, and the saved clustering model successfully reproduced its original customer assignments.

## 3. Business Problem

Retail organisations may benefit from identifying customer groups with different purchasing behaviours, spending patterns and engagement levels.

Customer segmentation can support the development of targeted marketing strategies, customer retention initiatives and personalised promotional activities.

This project demonstrates how machine learning can identify customer segments without requiring predefined classification labels.

The business scenario and customer records are fictional.

## 4. Project Objectives

- Demonstrate unsupervised machine learning.
- Generate a reproducible simulated customer dataset.
- Perform data quality assessment.
- Standardise numerical customer features.
- Evaluate alternative cluster sizes.
- Apply the Elbow Method.
- Evaluate silhouette scores.
- Compare additional clustering performance metrics.
- Develop customer segment profiles.
- Apply Principal Component Analysis.
- Generate illustrative business recommendations.
- Independently verify numerical calculations.
- Export a reusable clustering model.

## 5. Dataset Source

Dataset: Simulated Retail Customer Data.

The dataset was generated programmatically using NumPy and Pandas.

Random seed: 42.

All customer records are fictional. No actual customer records or confidential business information were used.

Four fictional customer populations were generated using different assumed statistical distributions.

The original population identifiers were not supplied to the clustering model.

No external dataset download was required.

Academic acceptance of simulated data should be confirmed before final submission.

## 6. Dataset Structure

| Description | Value |
|---|---:|
| Total customer records | 1,000 |
| Unique customer identifiers | 1,000 |
| Clustering features | 5 |
| Derived spending variables | 1 |
| Missing values | 0 |
| Candidate cluster sizes | 9 |
| Selected clusters | 4 |

## 7. Customer Variables

The dataset contains:

- Customer_ID
- Annual_Income_GBP
- Annual_Purchase_Frequency
- Average_Basket_Value_GBP
- Recency_Days
- Customer_Tenure_Months
- Estimated_Annual_Spend_GBP

Cluster assignments and descriptive segment names were added after model training.

## 8. Simulation Methodology

Four fictional customer populations were generated, each containing 250 observations.

The populations were designed using different assumptions relating to:

- Annual income.
- Annual purchase frequency.
- Average basket value.
- Days since the most recent purchase.
- Customer relationship duration.

Random variation was introduced using normal distributions.

Numerical clipping was applied to maintain positive and plausible simulated values.

The generated customer records were shuffled before clustering.

Because the simulation contains deliberately designed population structure, strong clustering results should not be interpreted as evidence of equivalent real-world performance.

## 9. Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Pathlib
- Threadpoolctl
- Spyder IDE
- Anaconda

## 10. Data Quality Assessment

The analytical workflow included:

- Customer record count verification.
- Unique identifier verification.
- Missing value detection.
- Numerical feature validation.
- Positive value verification.
- Data type assessment.
- Unique value assessment.
- Descriptive statistical analysis.

All implemented data quality assertions passed during execution.

## 11. Feature Selection

Five numerical features were selected for clustering:

1. Annual income.
2. Annual purchase frequency.
3. Average basket value.
4. Customer recency.
5. Customer tenure.

Customer identifiers were excluded because they do not represent meaningful numerical customer behaviour.

Estimated annual spending was excluded from the clustering features because it was derived directly from purchase frequency and average basket value.

This reduces direct duplication of spending information within the clustering process.

## 12. Feature Standardisation

StandardScaler was applied to the five selected numerical features.

Standardisation transforms features to approximately zero mean and unit variance.

This prevents variables with larger numerical scales, such as annual income, from automatically dominating Euclidean distance calculations.

Standardised feature means and standard deviations were independently verified.

## 13. K-Means Clustering

K-Means is an unsupervised machine learning algorithm that assigns observations to clusters based on their distance from cluster centroids.

The algorithm attempts to minimise the within-cluster sum of squared distances.

Model configuration:

- Random state: 42.
- Initialisations per candidate model: 20.
- Candidate cluster sizes: 2 to 10.
- Selected cluster size: 4.

No target classification labels were supplied during training.

## 14. Cluster Size Evaluation

Nine candidate cluster sizes were evaluated.

The evaluation included:

- Inertia.
- Silhouette score.
- Davies-Bouldin index.
- Calinski-Harabasz score.

The final number of clusters was selected using the highest silhouette score among the evaluated candidates.

## 15. Elbow Method

The Elbow Method examines changes in within-cluster sum of squares as the number of clusters increases.

A visualisation was generated to support the investigation of diminishing improvements in cluster compactness.

The Elbow Method was used as an exploratory visual assessment.

The final cluster count was selected using silhouette score rather than an automated elbow detection algorithm.

## 16. Silhouette Score

The silhouette score evaluates how closely observations relate to their assigned clusters compared with alternative clusters.

Its theoretical range is -1 to +1.

Higher values generally indicate stronger separation and cohesion.

The selected model achieved:

Silhouette score: 0.6093.

This indicates reasonably well-separated clusters within the simulated dataset.

It does not represent classification accuracy.

## 17. Davies-Bouldin Index

The Davies-Bouldin index measures cluster similarity using within-cluster dispersion and separation between clusters.

Lower values generally indicate better clustering structure.

Confirmed result: 0.5943.

This measurement supports the internal assessment of the selected clustering model.

## 18. Calinski-Harabasz Score

The Calinski-Harabasz score compares between-cluster dispersion with within-cluster dispersion.

Higher values generally indicate stronger cluster separation relative to internal dispersion.

Confirmed result: 2723.1137.

This metric should be interpreted in the context of the dataset and alternative candidate cluster sizes.

## 19. Clustering Inertia

Inertia measures the sum of squared distances between observations and their assigned cluster centroids.

Confirmed inertia: 543.3513.

The inertia calculation was independently reproduced using standardised customer features and their assigned centroids.

The numerical reconciliation passed.

## 20. Selected Clustering Model

Selected algorithm: K-Means.

Selected number of clusters: 4.

Selection methodology: Highest silhouette score among nine candidate cluster sizes.

The final model was implemented as a pipeline containing StandardScaler and KMeans.

The pipeline was fitted to the complete simulated customer dataset.

## 21. Final Clustering Performance

| Performance Metric | Confirmed Result |
|---|---:|
| Total customers | 1,000 |
| Clustering features | 5 |
| Candidate cluster sizes | 9 |
| Selected clusters | 4 |
| Silhouette score | 0.6093 |
| Davies-Bouldin index | 0.5943 |
| Calinski-Harabasz score | 2723.1137 |
| Inertia | 543.3513 |
| PCA explained variance | 92.31% |
| Numerical validation | 22/22 passed |

These results were confirmed from the actual Python console execution.

## 22. Principal Component Analysis

Principal Component Analysis was applied to reduce the five standardised customer features to two principal components for visualisation.

The first two principal components explained 92.31% of the total standardised feature variance.

This supports the use of a two-dimensional projection to visualise the customer segments.

PCA was used for visualisation rather than as the input to the final K-Means model.

The explained variance percentage is not a measure of classification accuracy.

## 23. Customer Segment Profiling

The customer profiles included:

- Number of customers.
- Average annual income.
- Average purchase frequency.
- Average basket value.
- Average customer recency.
- Average customer tenure.
- Average estimated annual spending.
- Total estimated annual spending.
- Percentage of customers.
- Percentage of estimated annual spending.

The detailed segment statistics were exported to Customer_Segment_Profiles.csv.

Individual segment figures should be obtained directly from the exported report.

## 24. Segment Naming Methodology

Customer segments were ranked according to average estimated annual spending.

Descriptive names were assigned after clustering.

The highest-spending segment was labelled Highest-Spend Segment.

The lowest-spending segment was labelled Lowest-Spend Segment.

Intermediate segments were identified using their spending ranks.

These names are analytical interpretations rather than predefined classification labels.

## 25. Estimated Annual Spending

Estimated annual spending was calculated using:

Annual Purchase Frequency × Average Basket Value

The total estimated annual spending across all 1,000 simulated customers was:

GBP 1,789,183.60.

This represents a calculated value based entirely on fictional customer records.

It does not represent actual company revenue or observed customer transactions.

The total was reconciled against the aggregated customer segment spending figures.

## 26. Illustrative Business Recommendations

The project generated example business recommendations based on customer segment characteristics.

Potential strategies include:

- Testing loyalty rewards for higher-spending customers.
- Testing premium product recommendations.
- Testing reactivation campaigns for less recently engaged customers.
- Testing relevant promotional offers.
- Encouraging repeat purchases.

These recommendations are illustrative and have not been validated using actual customer behaviour or controlled business experiments.

## 27. Numerical Validation

All 22 implemented numerical validation tests passed.

The validation procedures included:

1. Customer count verification.
2. Unique customer identifier verification.
3. Missing value verification.
4. Clustering feature count verification.
5. Finite feature value verification.
6. Positive feature value verification.
7. Standardised feature mean verification.
8. Standardised feature standard deviation verification.
9. Candidate cluster size count verification.
10. Selected cluster count verification.
11. Customer assignment count verification.
12. Cluster count reconciliation.
13. Customer share reconciliation.
14. Annual spending reconciliation.
15. Spending share reconciliation.
16. Annual spending calculation verification.
17. Silhouette score range verification.
18. Individual silhouette score reconciliation.
19. Independent inertia reconciliation.
20. PCA coordinate dimension verification.
21. PCA explained variance range verification.
22. Cluster selection verification.

Validation result: 22/22 passed.

These checks demonstrate internal numerical consistency rather than external business validity.

## 28. Model Persistence

The fitted clustering pipeline was exported as:

Selected_KMeans_Model.joblib

The saved model was reloaded and used to reproduce the original customer cluster assignments.

Saved model verification: PASSED.

Only trusted Joblib model files should be loaded.

## 29. Generated Visualisations

Fourteen PNG visualisations were generated:

- 01_Elbow_Method.png
- 02_Silhouette_Comparison.png
- 03_Davies_Bouldin_Comparison.png
- 04_Calinski_Harabasz_Comparison.png
- 05_PCA_Customer_Clusters.png
- 06_Customer_Count_by_Cluster.png
- 07_Average_Spend_by_Cluster.png
- 08_Total_Spend_by_Cluster.png
- 09_Purchase_Frequency_by_Cluster.png
- 10_Recency_by_Cluster.png
- 11_Income_vs_Spending.png
- 12_Cluster_Profile_Heatmap.png
- 13_Silhouette_Distribution.png
- 14_Feature_Correlation.png

## 30. Generated CSV Reports

Sixteen CSV files were specified in the analytical script:

- Simulated_Customer_Data.csv
- Data_Quality_Report.csv
- Descriptive_Statistics.csv
- Feature_Scaling_Report.csv
- Cluster_Evaluation_Results.csv
- Customer_Segment_Profiles.csv
- Customer_Cluster_Assignments.csv
- Cluster_Centroids.csv
- PCA_Customer_Coordinates.csv
- PCA_Explained_Variance.csv
- Customer_Silhouette_Scores.csv
- Final_Clustering_Metrics.csv
- Segment_Business_Recommendations.csv
- Feature_Correlation.csv
- Numerical_Validation.csv
- Execution_Time.csv

## 31. Generated Text Reports

Two text documentation reports were generated:

- Dataset_Source.txt
- Model_Performance_Report.txt

## 32. Output File Summary

| Output Category | Expected Files |
|---|---:|
| PNG visualisations | 14 |
| CSV analytical and dataset files | 16 |
| Text documentation reports | 2 |
| Saved clustering model | 1 |
| Total | 33 |

The Python console confirmed that 33 files were present in the generated output directory.

Individual exported filenames and file contents were not exhaustively audited.

## 33. Project File Structure

Main Python script:

ML_Customer_Segmentation_KMeans.py

README documentation:

README_ML_Customer_Segmentation_KMeans.md

Generated output directory:

ML_Customer_Segmentation_Results

The output directory contains the simulated dataset, analytical reports, visualisations, validation results and saved clustering model.

## 34. Reproduction Instructions

Install Python and the required libraries:

pip install pandas numpy matplotlib scikit-learn joblib threadpoolctl

Open ML_Customer_Segmentation_KMeans.py in Spyder or another compatible Python environment.

Execute the complete Python script.

The script automatically generates the simulated dataset, evaluates candidate clustering models, selects the final cluster count and exports the analytical results to the user's Documents folder.

Random seed 42 supports reproducibility.

Results and execution times may vary across software versions and computing environments.

## 35. Execution Performance

Observed script execution time: 6.74 seconds.

Scikit-learn version: 1.9.0.

The recorded execution time represents the automated analytical workflow up to the script's timing checkpoint, rather than total project development duration.

## 36. AI-Assisted Development

ChatGPT was used to assist with:

- Project planning.
- Simulated dataset design.
- Python script generation.
- Clustering methodology.
- Numerical validation design.
- Analytical visualisation development.
- Business recommendation examples.
- README preparation.

The generated script was executed in Spyder.

The final clustering metrics, numerical validation results, saved model verification and output file count were checked against the actual Python console results.

AI assistance does not replace independent understanding, numerical verification or academic responsibility.

## 37. Practical Applications

The project demonstrates transferable machine learning skills applicable to:

- Retail customer segmentation.
- Marketing analytics.
- Customer relationship management.
- Customer retention analysis.
- Purchasing behaviour analysis.
- Exploratory pattern discovery.
- Unsupervised machine learning.
- Business intelligence and decision support.

## 38. Project Limitations

- All customer records are simulated.
- The simulation contains deliberately designed population structure.
- No external customer dataset was used for validation.
- Internal clustering metrics do not establish commercial effectiveness.
- K-Means is sensitive to feature selection and scaling.
- K-Means may not adequately represent irregularly shaped clusters.
- Cluster assignments may vary with different data distributions.
- Segment names are descriptive interpretations.
- Estimated spending does not represent actual revenue.
- Business recommendations have not been experimentally validated.
- Academic acceptance of simulated data remains to be confirmed.

The project is intended for educational and portfolio demonstration purposes.

## 39. Future Improvements

Potential future developments include:

- Applying the workflow to an approved real-world retail dataset.
- Comparing K-Means with hierarchical clustering.
- Evaluating DBSCAN and Gaussian Mixture Models.
- Assessing cluster stability across multiple random seeds.
- Investigating alternative feature selection strategies.
- Conducting sensitivity analysis.
- Testing business recommendations through controlled experiments.
- Monitoring changes in customer segment membership over time.

These improvements represent proposed future work and were not implemented in the current project.

## 40. Conclusion

The Customer Segmentation Using K-Means Clustering project demonstrates a structured unsupervised machine learning workflow involving simulated data generation, data quality assessment, feature standardisation, cluster evaluation, customer profiling, dimensionality reduction and numerical verification.

Four customer clusters were selected using the highest silhouette score among nine candidate cluster sizes.

The selected model achieved:

- Silhouette score: 0.6093.
- Davies-Bouldin index: 0.5943.
- Calinski-Harabasz score: 2723.1137.
- Inertia: 543.3513.
- PCA explained variance: 92.31%.

The total estimated simulated annual spending was GBP 1,789,183.60.

All 22 implemented numerical validation tests passed.

The saved model successfully reproduced its original customer assignments.

The analytical workflow generated 33 output files, with a recorded execution time of 6.74 seconds.

## 41. Project Status

Python script development, simulated dataset generation, unsupervised model training, cluster size evaluation, customer profiling, implemented numerical validation, visualisation generation and model persistence have been completed.

The Python console displayed:

ALL NUMERICAL VALIDATION TESTS PASSED

MACHINE LEARNING PROJECT COMPLETED SUCCESSFULLY

This project represents the first Unsupervised Learning project and the third overall project within the Machine Learning portfolio.

Academic acceptance of the simulated dataset, final portfolio packaging, documentation review and submission remain outstanding.