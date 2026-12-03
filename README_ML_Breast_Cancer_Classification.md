# Breast Cancer Classification Using Machine Learning

## 1. Project Information

- Portfolio: Machine Learning
- Project Number: 1 of 6
- Category: Supervised Learning – Classification
- Development Date: 1 December 2026
- Development Environment: Spyder and Anaconda
- Programming Language: Python
- Purpose: Educational and academic research

## 2. Executive Summary

This project demonstrates the application of supervised machine learning to the classification of breast cancer observations into benign and malignant categories.

Four classification algorithms and a baseline classifier were developed, trained, compared and evaluated using the Wisconsin Breast Cancer dataset.

Logistic Regression was selected through five-fold stratified cross-validation and achieved a held-out test accuracy of 96.49%.

All 15 implemented numerical validation tests passed, and the saved model successfully reproduced its original test predictions.

## 3. Project Objectives

- Demonstrate supervised machine learning classification.
- Perform exploratory data analysis.
- Assess dataset quality and completeness.
- Implement reproducible training and testing procedures.
- Compare multiple classification algorithms.
- Prevent preprocessing-related data leakage.
- Evaluate classification performance.
- Independently verify calculated performance metrics.
- Generate analytical visualisations.
- Export a reusable trained machine learning model.

## 4. Dataset Information

Dataset: Wisconsin Diagnostic Breast Cancer Dataset.

Source: Scikit-learn built-in datasets.

Original dataset repository: UCI Machine Learning Repository.

Dataset reference:

https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html

The dataset was loaded directly using the scikit-learn load_breast_cancer function.

No external dataset download was required.

## 5. Dataset Structure

| Description | Value |
|---|---:|
| Total observations | 569 |
| Predictor features | 30 |
| Target variables | 1 |
| Benign observations | 357 |
| Malignant observations | 212 |
| Classification categories | 2 |
| Missing values | 0 |

## 6. Target Variable

The original scikit-learn target labels were transformed to make malignant observations the positive classification category.

Final target encoding:

- 0 = Benign
- 1 = Malignant

This transformation allows precision, recall and F1-score to be interpreted in relation to malignant observations.

## 7. Technologies and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Pathlib
- Spyder IDE
- Anaconda

## 8. Data Quality Assessment

The analytical workflow included:

- Dataset dimension verification.
- Missing value detection.
- Duplicate record detection.
- Numerical feature validation.
- Target classification validation.
- Feature data type assessment.
- Unique value assessment.
- Descriptive statistical analysis.

The implemented dataset quality assertions passed during execution.

## 9. Exploratory Data Analysis

Exploratory analysis included:

- Classification distribution.
- Descriptive statistics.
- Feature distributions.
- Feature correlations.
- Training and testing dataset distribution.
- Random Forest feature importance.

The exploratory analysis supported understanding of the dataset and model behaviour.

## 10. Training and Testing Strategy

The dataset was divided using an 80:20 stratified training and testing split.

| Dataset | Records |
|---|---:|
| Training | 455 |
| Testing | 114 |
| Total | 569 |

Random state: 42.

Stratification was applied to preserve the relative distribution of the target classes.

Training and testing row indices were checked to ensure that no observations overlapped.

## 11. Data Preprocessing

StandardScaler was incorporated into machine learning pipelines for algorithms requiring feature scaling.

Scaling was applied to:

- Logistic Regression.
- Support Vector Machine.
- K-Nearest Neighbours.

Preprocessing was fitted within the training pipelines rather than on the complete dataset, reducing the risk of data leakage.

## 12. Machine Learning Algorithms

The following classifiers were implemented:

### Baseline Classifier

DummyClassifier was used to establish a reference performance benchmark.

### Logistic Regression

A statistical classification algorithm that estimates class probabilities using predictor variables.

### Random Forest

An ensemble classification algorithm combining multiple decision trees.

The model used 150 estimators.

### Support Vector Machine

A classification algorithm using a radial basis function kernel.

Probability estimation was enabled for ROC AUC evaluation.

### K-Nearest Neighbours

A distance-based classification algorithm using five nearest neighbours.

## 13. Cross-Validation Methodology

Five-fold stratified cross-validation was implemented using the training dataset.

The following performance measurements were calculated:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- ROC AUC.
- F1-score standard deviation.

The final model was selected using mean cross-validation F1-score.

The held-out test dataset was not used to select the winning model.

## 14. Selected Machine Learning Model

Selected model: Logistic Regression.

Logistic Regression achieved the highest mean training cross-validation F1-score among the evaluated models.

The selected model was subsequently evaluated using the held-out testing dataset.

## 15. Final Model Performance

| Performance Metric | Result |
|---|---:|
| Accuracy | 96.49% |
| Precision | 97.50% |
| Recall | 92.86% |
| F1-score | 95.12% |
| ROC AUC | 0.9960 |
| Specificity | 98.61% |

These results were obtained from the actual Python console execution.

## 16. Confusion Matrix

| Actual Classification | Predicted Benign | Predicted Malignant |
|---|---:|---:|
| Benign | 71 | 1 |
| Malignant | 3 | 39 |

Confusion matrix summary:

- True negatives: 71
- False positives: 1
- False negatives: 3
- True positives: 39
- Total test observations: 114
- Correct predictions: 110
- Incorrect predictions: 4

## 17. Accuracy Verification

Accuracy was independently reconciled using the confusion matrix.

Accuracy = Correct Predictions / Total Predictions

Accuracy = 110 / 114

Accuracy = 96.49%

The independently calculated accuracy agreed with the scikit-learn accuracy measurement.

## 18. Precision Verification

Precision = True Positives / (True Positives + False Positives)

Precision = 39 / 40

Precision = 97.50%

## 19. Recall Verification

Recall = True Positives / (True Positives + False Negatives)

Recall = 39 / 42

Recall = 92.86%

Three malignant observations were incorrectly classified as benign.

## 20. F1-Score Verification

F1-score represents the harmonic mean of precision and recall.

F1-score = 2 × Precision × Recall / (Precision + Recall)

The independently calculated F1-score was approximately 95.12%.

## 21. Specificity Verification

Specificity = True Negatives / (True Negatives + False Positives)

Specificity = 71 / 72

Specificity = 98.61%

## 22. ROC AUC Analysis

The selected Logistic Regression model achieved a ROC AUC of 0.9960 on the held-out test dataset.

This indicates strong discrimination between the two classes within this particular benchmark evaluation.

ROC AUC is a ranking-based performance measurement and should not be interpreted as classification accuracy or clinical reliability.

## 23. Feature Importance Analysis

Random Forest feature importance was generated to examine the relative contribution of predictor variables within the Random Forest model.

The ten highest-ranked features were visualised.

Feature importance does not establish medical causation and does not directly explain the selected Logistic Regression model.

## 24. Numerical Validation

All 15 implemented numerical validation tests passed.

The validation procedures included:

1. Dataset dimension verification.
2. Classification count reconciliation.
3. Training and testing count reconciliation.
4. Training and testing row overlap verification.
5. Prediction count verification.
6. Confusion matrix reconciliation.
7. Independent accuracy calculation.
8. Independent precision calculation.
9. Independent recall calculation.
10. Independent F1-score calculation.
11. Independent specificity calculation.
12. Prediction probability range verification.
13. Feature importance reconciliation.
14. Prediction report reconciliation.
15. Cross-validation model selection verification.

Validation result: 15/15 passed.

## 25. Model Persistence

The selected Logistic Regression pipeline was exported as:

Selected_Classification_Model.joblib

The saved model was reloaded and used to reproduce the original testing predictions.

The saved model prediction verification passed.

Only trusted Joblib model files should be loaded.

## 26. Generated Visualisations

Ten PNG visualisations were generated:

1. Class distribution.
2. Training and testing dataset sizes.
3. Cross-validation comparison.
4. Held-out test model comparison.
5. Selected model confusion matrix.
6. ROC curves.
7. Random Forest feature importance.
8. Feature distribution.
9. Feature correlation matrix.
10. Prediction probability distribution.

## 27. Generated CSV Reports

Twelve CSV reports were generated:

- Class_Distribution.csv
- Cross_Validation_Results.csv
- Data_Quality_Report.csv
- Descriptive_Statistics.csv
- Execution_Time.csv
- Model_Test_Results.csv
- Numerical_Validation.csv
- Random_Forest_Feature_Importance.csv
- Selected_Model_Metrics.csv
- Test_Predictions.csv
- Train_Test_Split.csv
- Training_Feature_Correlation.csv

## 28. Documentation Reports

Three text documentation reports were generated:

- Classification_Reports.txt
- Dataset_Source.txt
- Model_Performance_Report.txt

## 29. Output File Verification

| Output Category | Files |
|---|---:|
| PNG visualisations | 10 |
| CSV analytical reports | 12 |
| Text documentation reports | 3 |
| Saved classification model | 1 |
| Total | 26 |

All 26 expected output filenames were confirmed present in File Explorer.

Individual exported file contents were not exhaustively audited.

## 30. Project File Structure

Main Python script:

ML_Breast_Cancer_Classification.py

README documentation:

README_ML_Breast_Cancer_Classification.md

Generated output directory:

ML_Breast_Cancer_Results

The output directory contains the visualisations, analytical reports, validation results and saved classification model.

## 31. Reproduction Instructions

Install Python and the required libraries:

pip install pandas numpy matplotlib scikit-learn joblib

Open ML_Breast_Cancer_Classification.py in Spyder or another compatible Python environment.

Execute the complete Python script.

The script automatically loads the built-in dataset, trains the classification models, evaluates performance and generates the analytical output directory.

The random state is fixed at 42 to support reproducibility.

Results and execution times may vary across software versions and computing environments.

## 32. Execution Performance

The observed Python script execution time was 9.76 seconds.

This measurement represents automated script execution rather than the total project development duration.

## 33. AI-Assisted Development

ChatGPT was used to assist with project planning, Python script generation, methodological design and README preparation.

The generated script was executed in Spyder, and the reported results were checked against the console output and generated file listing.

AI assistance does not replace independent understanding, numerical verification or academic responsibility.

## 34. Practical Applications

The project demonstrates transferable machine learning skills applicable to:

- Binary classification.
- Predictive analytics.
- Statistical model comparison.
- Model performance monitoring.
- Data quality assessment.
- Reproducible analytical workflows.
- Classification error analysis.

## 35. Project Limitations

- The dataset is a relatively small historical benchmark.
- No independent external clinical validation was performed.
- Population representativeness was not assessed.
- Model performance may vary with different dataset splits.
- Predicted probabilities are not validated clinical risk estimates.
- Feature importance does not establish causation.
- The selected model produced four incorrect test predictions.
- No production deployment or clinical safety assessment was conducted.

This project is strictly intended for educational purposes and must not be used for clinical diagnosis or medical decision-making.

## 36. Future Improvements

Potential future developments include:

- Hyperparameter optimisation.
- Repeated stratified cross-validation.
- External dataset validation.
- Probability calibration.
- Confidence interval estimation.
- Additional model explainability techniques.
- Evaluation of classification threshold trade-offs.

These improvements are proposed future work and were not implemented in the current project.

## 37. Conclusion

The Breast Cancer Classification Using Machine Learning project demonstrates a structured supervised learning workflow involving data quality assessment, exploratory analysis, model training, cross-validation, classification evaluation and numerical verification.

Logistic Regression was selected using training cross-validation and achieved 96.49% accuracy, 97.50% precision, 92.86% recall and a 95.12% F1-score on the held-out testing dataset.

The model correctly classified 110 of 114 test observations.

All 15 implemented numerical validation tests passed, and the saved model successfully reproduced its original predictions.

The analytical workflow generated 26 output files and completed execution in 9.76 seconds.

## 38. Project Status

Python script development, dataset loading, supervised model training, cross-validation, held-out testing, implemented numerical validation, visualisation generation and model persistence have been completed.

The Python console displayed:

ALL NUMERICAL VALIDATION TESTS PASSED

MACHINE LEARNING PROJECT COMPLETED SUCCESSFULLY

All 26 expected output files were confirmed present.

This project represents the first Supervised Learning project and the first overall project within the Machine Learning portfolio.

Final portfolio packaging, dataset redistribution checks, academic requirements review and submission remain outstanding.