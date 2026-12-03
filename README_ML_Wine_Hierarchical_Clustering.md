# Wine Segmentation Using Hierarchical Clustering

## 1. Project Information

- Portfolio: Machine Learning
- Project Number: 4 of 6
- Category: Unsupervised Learning
- Algorithm: Agglomerative Hierarchical Clustering
- Development Date: 2 December 2026
- Programming Language: Python
- Development Environment: Spyder and Anaconda
- Dataset: Scikit-learn Wine Dataset

## 2. Executive Summary

This project demonstrates unsupervised machine learning using hierarchical clustering to identify groups of wines based on their chemical characteristics.

The dataset contains 178 real-world observations and 13 numerical features.

Twenty-eight candidate clustering configurations were evaluated using four linkage methods and seven candidate cluster sizes.

Ward linkage with three clusters was selected using the highest silhouette score.

The selected model achieved an Adjusted Rand Index of 0.7899 when compared with the original reference cultivar labels.

All 25 implemented numerical validation tests passed, and the saved model verification was successful.

## 3. Project Objectives

- Demonstrate hierarchical unsupervised machine learning.
- Perform data quality assessment.
- Standardise numerical features.
- Compare alternative hierarchical linkage methods.
- Evaluate alternative cluster sizes.
- Generate a hierarchical dendrogram.
- Develop chemical feature profiles for discovered clusters.
- Apply Principal Component Analysis.
- Evaluate agreement with reference cultivar labels.
- Perform numerical validation.
- Export analytical reports and a fitted model bundle.

## 4. Dataset Source

Dataset: Scikit-learn Wine Dataset.

Original source: UCI Wine Dataset.

Dataset reference:

https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_wine.html

The dataset was loaded directly using the load_wine function.

Unlike the preceding simulated customer segmentation project, this project uses a real-world historical benchmark dataset.

No additional dataset download was required.

## 5. Dataset Structure

| Description | Value |
|---|---:|
| Total observations | 178 |
| Numerical features | 13 |
| Reference cultivars | 3 |
| Missing values | 0 |
| Candidate clustering configurations | 28 |
| Selected clusters | 3 |

## 6. Numerical Features

The thirteen chemical features are:

1. Alcohol.
2. Malic acid.
3. Ash.
4. Alcalinity of ash.
5. Magnesium.
6. Total phenols.
7. Flavanoids.
8. Nonflavanoid phenols.
9. Proanthocyanins.
10. Colour intensity.
11. Hue.
12. OD280/OD315 of diluted wines.
13. Proline.

The original reference cultivar labels were excluded from the clustering features.

## 7. Technologies and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- SciPy
- Joblib
- Pathlib
- Spyder IDE
- Anaconda

## 8. Data Quality Assessment

The analytical workflow included:

- Dataset dimension verification.
- Missing value detection.
- Duplicate feature row assessment.
- Numerical feature validation.
- Data type assessment.
- Unique value assessment.
- Minimum and maximum value analysis.
- Descriptive statistical analysis.

The implemented dataset quality assertions passed during execution.

## 9. Feature Standardisation

StandardScaler was applied to all thirteen numerical features.

Standardisation transforms features to approximately zero mean and unit variance.

This reduces the influence of differences in numerical measurement scales when calculating distances between observations.

Standardised feature means and standard deviations were verified through numerical validation.

## 10. Hierarchical Clustering Methodology

Agglomerative hierarchical clustering is a bottom-up unsupervised learning approach.

Each observation initially forms an individual cluster.

Clusters are progressively merged according to a selected linkage criterion until the required clustering structure is obtained.

Four linkage methods were evaluated in this project.

## 11. Linkage Methods

### Ward Linkage

Ward linkage merges clusters in a manner that minimises the increase in within-cluster variance.

### Complete Linkage

Complete linkage considers the maximum distance between observations belonging to different clusters.

### Average Linkage

Average linkage considers the average pairwise distance between observations belonging to different clusters.

### Single Linkage

Single linkage considers the minimum distance between observations belonging to different clusters.

## 12. Candidate Model Evaluation

Seven candidate cluster sizes were evaluated for each linkage method.

Candidate cluster sizes ranged from 2 to 8.

Total candidate configurations:

4 linkage methods × 7 cluster sizes = 28 configurations.

The following internal clustering metrics were calculated:

- Silhouette score.
- Davies-Bouldin index.
- Calinski-Harabasz score.

The final model was selected using the highest silhouette score, with the Davies-Bouldin index used as a secondary ordering criterion.

## 13. Selected Clustering Model

- Algorithm: Agglomerative Clustering.
- Selected linkage: Ward.
- Selected number of clusters: 3.
- Distance methodology: Euclidean.
- Model selection criterion: Highest silhouette score.

The reference cultivar labels were not used during clustering or model selection.

## 14. Final Model Performance

| Performance Metric | Confirmed Result |
|---|---:|
| Selected linkage | Ward |
| Selected clusters | 3 |
| Silhouette score | 0.2774 |
| Davies-Bouldin index | 1.4186 |
| Calinski-Harabasz score | 67.6475 |
| Adjusted Rand Index | 0.7899 |
| Normalised Mutual Information | 0.7865 |
| PCA explained variance | 55.41% |
| Numerical validation | 25/25 passed |

These results were confirmed from the actual Python console execution.

## 15. Silhouette Score Interpretation

The silhouette score measures cluster cohesion and separation.

Its theoretical range is -1 to +1.

The selected model achieved a silhouette score of 0.2774.

This indicates some meaningful clustering structure, although the clusters are not strongly separated in the standardised feature space.

The silhouette score is not classification accuracy.

## 16. Davies-Bouldin Index

The Davies-Bouldin index evaluates within-cluster dispersion relative to separation between clusters.

Lower values generally indicate better clustering structure.

The selected model achieved a Davies-Bouldin index of 1.4186.

## 17. Calinski-Harabasz Score

The Calinski-Harabasz score compares between-cluster dispersion with within-cluster dispersion.

Higher values generally indicate stronger separation relative to internal dispersion.

The selected model achieved a Calinski-Harabasz score of 67.6475.

This metric should be interpreted in relation to the dataset and alternative clustering configurations.

## 18. Hierarchical Dendrogram

A hierarchical dendrogram was generated using the selected Ward linkage methodology.

The dendrogram illustrates the progressive merging of observations and clusters.

The visualisation was truncated to display the final 30 leaves or merged groups for readability.

The complete hierarchical linkage matrix was exported separately.

The linkage matrix contained 177 merge operations for 178 observations.

## 19. External Reference Evaluation

The original dataset contains reference cultivar labels.

These labels were excluded from model training and model selection.

After the final clustering configuration was selected, the discovered clusters were compared with the reference cultivars.

The evaluation included:

- Adjusted Rand Index.
- Normalised Mutual Information.
- Cluster-to-cultivar cross-tabulation.

This comparison assesses agreement with known reference groups without converting the clustering workflow into supervised learning.

## 20. Adjusted Rand Index

The Adjusted Rand Index measures agreement between two sets of group assignments while adjusting for chance agreement.

The selected model achieved:

Adjusted Rand Index: 0.7899.

This indicates substantial agreement between the discovered clusters and the reference cultivar groups.

It does not represent 78.99% classification accuracy.

## 21. Normalised Mutual Information

Normalised Mutual Information measures shared information between two sets of group assignments.

The selected model achieved:

Normalised Mutual Information: 0.7865.

This indicates substantial correspondence between the discovered clusters and the reference cultivar labels.

## 22. Principal Component Analysis

Principal Component Analysis was applied to reduce thirteen standardised numerical features to two principal components for visualisation.

The first two principal components explained 55.41% of the standardised feature variance.

PCA was used for visualisation rather than as the input to the final hierarchical clustering model.

The two-dimensional projection does not preserve all information contained in the original thirteen features.

## 23. Cluster Profiling

The analytical workflow generated profiles for each discovered cluster.

The profiles included:

- Number of observations.
- Percentage of total observations.
- Average chemical feature values.
- Standardised chemical feature means.

Detailed cluster profiles were exported to CSV files.

Individual cluster statistics can be examined directly using the generated reports.

## 24. Feature Correlation Analysis

A correlation matrix was generated for the thirteen numerical features.

The analysis supports investigation of relationships between chemical measurements.

Correlation does not establish causation.

## 25. Numerical Validation

All 25 implemented numerical validation tests passed.

The validation procedures included:

1. Dataset record count verification.
2. Numerical feature count verification.
3. Unique wine identifier verification.
4. Missing value verification.
5. Finite feature value verification.
6. Reference label exclusion verification.
7. Standardised feature mean verification.
8. Standardised feature standard deviation verification.
9. Candidate model count verification.
10. Selected cluster count verification.
11. Observation assignment verification.
12. Cluster count reconciliation.
13. Cluster share reconciliation.
14. Silhouette score range verification.
15. Individual silhouette score reconciliation.
16. Davies-Bouldin index range verification.
17. Calinski-Harabasz score range verification.
18. Adjusted Rand Index range verification.
19. Normalised Mutual Information range verification.
20. Reference comparison reconciliation.
21. PCA coordinate dimension verification.
22. PCA explained variance range verification.
23. Linkage matrix dimension verification.
24. Final hierarchy observation count verification.
25. Model selection verification.

Validation result: 25/25 passed.

These tests establish internal numerical consistency rather than independent external predictive validity.

## 26. Model Persistence

The fitted model bundle was exported as:

Hierarchical_Clustering_Model.joblib

The saved bundle contains:

- Fitted Agglomerative Clustering model.
- Fitted StandardScaler.
- Fitted PCA transformation.
- Feature names.
- Selected linkage method.
- Selected cluster count.
- Original cluster assignments.

The saved bundle was reloaded, and the original cluster assignments and preprocessing transformations were verified.

Saved model verification: PASSED.

Agglomerative Clustering does not provide a standard prediction method for assigning unseen observations to the fitted clusters.

Only trusted Joblib files should be loaded.

## 27. Generated Visualisations

Fourteen PNG visualisations were generated:

- 01_Silhouette_Comparison.png
- 02_Davies_Bouldin_Comparison.png
- 03_Calinski_Harabasz_Comparison.png
- 04_Hierarchical_Dendrogram.png
- 05_PCA_Cluster_Visualisation.png
- 06_PCA_Reference_Cultivars.png
- 07_Cluster_Counts.png
- 08_Cluster_Profile_Heatmap.png
- 09_Cluster_Reference_Comparison.png
- 10_Silhouette_Distribution.png
- 11_Feature_Correlation.png
- 12_PCA_Explained_Variance.png
- 13_Feature_Distributions.png
- 14_Alcohol_vs_Flavanoids.png

## 28. Generated CSV Reports

Eighteen CSV files were specified in the analytical script:

- Wine_Dataset.csv
- Data_Quality_Report.csv
- Descriptive_Statistics.csv
- Feature_Scaling_Report.csv
- Cluster_Evaluation_Results.csv
- Wine_Cluster_Assignments.csv
- Cluster_vs_Reference_Cultivar.csv
- Wine_Cluster_Profiles.csv
- Standardised_Cluster_Profiles.csv
- PCA_Wine_Coordinates.csv
- PCA_Explained_Variance.csv
- PCA_Feature_Loadings.csv
- Hierarchical_Linkage_Matrix.csv
- Individual_Silhouette_Scores.csv
- Final_Clustering_Metrics.csv
- Feature_Correlation.csv
- Numerical_Validation.csv
- Execution_Time.csv

## 29. Generated Text Reports

Three text documentation reports were generated:

- Dataset_Source.txt
- Clustering_Methodology.txt
- Model_Performance_Report.txt

## 30. Output File Summary

| Output Category | Files |
|---|---:|
| PNG visualisations | 14 |
| CSV analytical and dataset files | 18 |
| Text documentation reports | 3 |
| Saved model bundle | 1 |
| Total | 36 |

The Python console confirmed that 36 files were present in the generated output directory.

The initial estimate of 35 files was corrected following execution.

Individual exported filenames and file contents were not exhaustively audited.

## 31. Project File Structure

Main Python script:

ML_Wine_Hierarchical_Clustering.py

README documentation:

README_ML_Wine_Hierarchical_Clustering.md

Generated output directory:

ML_Wine_Hierarchical_Results

## 32. Reproduction Instructions

Install Python and the required libraries:

pip install pandas numpy matplotlib scikit-learn scipy joblib

Open ML_Wine_Hierarchical_Clustering.py in Spyder or another compatible Python environment.

Execute the complete Python script.

The script automatically loads the built-in dataset, standardises the numerical features, evaluates candidate clustering configurations, selects the final model and exports analytical results to the user's Documents folder.

Results and execution times may vary across software versions and computing environments.

## 33. Execution Performance

Observed script execution time: 7.38 seconds.

This measurement represents the automated analytical workflow up to the script's timing checkpoint rather than the total project development duration.

## 34. AI-Assisted Development

ChatGPT was used to assist with project planning, dataset selection, Python script generation, clustering methodology, numerical validation, analytical visualisations and README preparation.

The generated script was executed in Spyder.

The final performance metrics, validation results, saved model verification and output file count were checked against the actual Python console results.

AI assistance does not replace independent understanding, numerical verification or academic responsibility.

## 35. Practical Applications

The project demonstrates transferable analytical skills applicable to:

- Product segmentation.
- Chemical composition analysis.
- Exploratory pattern discovery.
- Hierarchical grouping.
- Cluster profiling.
- Dimensionality reduction.
- Unsupervised machine learning.
- Benchmark evaluation.

The project does not establish commercial wine quality, pricing or consumer preferences.

## 36. Project Limitations

- The dataset is a relatively small historical benchmark.
- No independent external dataset was used.
- The silhouette score indicates limited cluster separation.
- Reference cultivar agreement was evaluated on the same observations used for clustering.
- Internal clustering metrics are not classification accuracy.
- PCA retains only part of the original feature variance.
- Hierarchical clustering is sensitive to feature scaling and linkage selection.
- The fitted model does not provide a standard prediction method for unseen observations.
- Commercial effectiveness was not assessed.

## 37. Future Improvements

Potential future developments include:

- Comparing hierarchical clustering with K-Means and DBSCAN.
- Evaluating cluster stability through resampling.
- Investigating alternative distance metrics.
- Assessing alternative feature selection strategies.
- Applying the workflow to additional approved datasets.
- Developing more detailed cluster interpretation methods.

These improvements represent proposed future work and were not implemented in the current project.

## 38. Conclusion

The Wine Segmentation Using Hierarchical Clustering project demonstrates a structured unsupervised machine learning workflow using a real-world benchmark dataset.

Ward linkage with three clusters was selected from 28 candidate configurations.

The final model achieved:

- Silhouette score: 0.2774.
- Davies-Bouldin index: 1.4186.
- Calinski-Harabasz score: 67.6475.
- Adjusted Rand Index: 0.7899.
- Normalised Mutual Information: 0.7865.
- PCA explained variance: 55.41%.

All 25 implemented numerical validation tests passed.

The saved model verification was successful.

The analytical workflow generated 36 output files, with a recorded execution time of 7.38 seconds.

## 39. Project Status

Python script development, dataset loading, hierarchical clustering, model selection, reference cultivar evaluation, implemented numerical validation, visualisation generation and model persistence have been completed.

The Python console displayed:

MACHINE LEARNING PROJECT COMPLETED SUCCESSFULLY

This project represents the second Unsupervised Learning project and the fourth overall project within the Machine Learning portfolio.

Final portfolio packaging, dataset redistribution checks, academic requirements review and submission remain outstanding.

END OF README