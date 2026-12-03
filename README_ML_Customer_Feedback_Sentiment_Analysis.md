# Customer Feedback Sentiment Analysis Using Natural Language Processing

## 1. Project Information

- Project Number: 5 of 6
- Portfolio: Machine Learning
- Category: AI Application – Natural Language Processing (NLP)
- Project Date: 2 December 2026
- Development Environment: Spyder
- Programming Language: Python 3.14.6
- Scikit-learn Version: 1.9.0
- Operating System: Windows

## 2. Executive Summary

This project develops a machine learning application capable of classifying customer feedback into positive and negative sentiment categories.

The project uses real-world labelled customer reviews from Amazon and Yelp, obtained from the UCI Machine Learning Repository.

The analytical workflow includes data acquisition, text preprocessing, duplicate detection, feature extraction, model comparison, cross-validation, held-out testing, numerical verification and model persistence.

Logistic Regression was selected based on the highest mean macro F1 score during training cross-validation.

The selected model achieved a held-out test accuracy of 81.86%, compared with a baseline accuracy of 50.13%.

All 24 implemented numerical validation tests passed, and 34 output files were generated.

## 3. Business Problem

Organisations receive substantial volumes of customer feedback through online reviews and digital communication channels.

Manually reviewing individual comments can be time-consuming and difficult to scale.

Natural Language Processing provides an opportunity to automatically identify sentiment patterns and prioritise customer feedback for further investigation.

## 4. Project Objectives

- Develop a binary sentiment classification application.
- Analyse real-world customer feedback.
- Implement reproducible text preprocessing.
- Compare alternative classification algorithms.
- Prevent identical review text from appearing in both training and testing datasets.
- Evaluate model performance using appropriate classification metrics.
- Identify influential textual features.
- Demonstrate predictions on newly written feedback.
- Save and verify the trained model.
- Document limitations and potential business applications.

## 5. Dataset Source

Dataset: UCI Sentiment Labelled Sentences

Creator: Dimitrios Kotzias

Publication Year: 2015

DOI: 10.24432/C57604

Source:

https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences

Associated research paper:

From Group to Individual Labels using Deep Features, Kotzias et al., KDD 2015.

The complete benchmark contains 3,000 labelled sentences from Amazon, Yelp and IMDb.

## 6. Dataset Selection

The Amazon and Yelp subsets were selected because they relate directly to product and customer service experiences.

| Source | Original Records |
|---|---:|
| Amazon | 1,000 |
| Yelp | 1,000 |
| Total | 2,000 |

The IMDb subset was excluded to maintain the customer feedback focus.

An existing 21-record customer feedback dataset was initially inspected but was not used for training because of its limited size.

## 7. Dataset Files

The original source files are:

- amazon_cells_labelled.txt
- yelp_labelled.txt

The files were downloaded from UCI and extracted into the Windows Downloads directory.

## 8. Target Variable

The target variable is Sentiment.

- 0 = Negative
- 1 = Positive

This is a binary classification problem.

Neutral sentiment is not a trained classification category.

## 9. Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Regular expressions
- Pathlib

## 10. Data Acquisition

The Python script automatically reads the two downloaded text files.

Each review is separated from its corresponding sentiment label using the tab delimiter.

A source identifier and unique review identifier are assigned to support traceability.

## 11. Data Quality Assessment

The dataset was checked for empty review text, conflicting labels and duplicate normalised reviews.

The confirmed results were:

| Data Quality Metric | Result |
|---|---:|
| Original reviews | 2,000 |
| Duplicate reviews removed | 17 |
| Conflicting label rows removed | 0 |
| Empty reviews removed | 0 |
| Final cleaned reviews | 1,983 |

## 12. Data Reconciliation

Original records minus removed duplicate records:

2,000 - 17 = 1,983

The cleaned dataset count was successfully reconciled against the original dataset.

## 13. Text Preprocessing

The preprocessing workflow includes:

- Conversion to lowercase.
- Apostrophe normalisation.
- Removal of unnecessary whitespace.
- Detection of empty text.
- Detection of conflicting labels.
- Removal of duplicate normalised text.

Negation words such as not, no and never were retained.

Aggressive stop-word removal was avoided because these words may influence sentiment interpretation.

## 14. Exploratory Data Analysis

Exploratory analysis includes:

- Sentiment distribution.
- Review source distribution.
- Word count statistics.
- Character count statistics.
- Review length distributions.

These analyses provide descriptive information about the dataset before model evaluation.

## 15. Training and Testing Strategy

The cleaned dataset was divided using an approximately 80:20 stratified training and testing split.

| Partition | Records |
|---|---:|
| Training | 1,586 |
| Testing | 397 |
| Total | 1,983 |

Random seed: 42.

Stratification was applied to preserve the sentiment class proportions.

## 16. Data Leakage Prevention

Duplicate normalised reviews were removed before splitting the dataset.

The training and testing partitions were checked for overlapping review identifiers and identical normalised review text.

TF-IDF feature extraction was incorporated into machine learning pipelines so that vocabulary fitting occurred within the training process.

The held-out testing dataset was excluded from model selection.

Near-duplicate or semantically similar reviews may still remain.

## 17. Natural Language Processing

Natural Language Processing enables computational analysis of human language.

In this project, customer feedback is transformed into numerical representations that can be processed by machine learning classification algorithms.

## 18. TF-IDF Feature Extraction

Term Frequency–Inverse Document Frequency represents text using weighted textual features.

The project uses:

- Unigrams.
- Bigrams.
- Minimum document frequency of 2.
- Maximum vocabulary limit of 15,000.
- Sublinear term frequency scaling.

The final selected model contained 2,778 vocabulary features.

## 19. Candidate Models

Three candidate models were evaluated:

1. Dummy Classifier baseline.
2. Logistic Regression.
3. Multinomial Naive Bayes.

The baseline provides a reference against which the trained classification models can be assessed.

## 20. Cross-Validation

Five-fold stratified cross-validation was performed using the training dataset.

The evaluation metrics included:

- Accuracy.
- Macro precision.
- Macro recall.
- Macro F1.
- ROC AUC.

The selected model was determined using the highest mean training cross-validation macro F1 score.

## 21. Selected Model

Selected algorithm: Logistic Regression.

Logistic Regression estimates the probability of membership in a sentiment category based on the numerical textual features.

Model selection was based on training cross-validation rather than held-out test performance.

## 22. Final Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 0.8186 |
| Macro Precision | 0.8243 |
| Macro Recall | 0.8185 |
| Macro F1 | 0.8178 |
| ROC AUC | 0.9078 |
| Baseline Accuracy | 0.5013 |
| Vocabulary Size | 2,778 |

The selected model correctly classified approximately 81.86% of the held-out reviews.

## 23. Baseline Comparison

Selected model accuracy: 81.86%.

Baseline accuracy: 50.13%.

Absolute improvement: approximately 31.73 percentage points.

This demonstrates improved classification performance over the baseline on the held-out benchmark dataset.

It does not establish equivalent performance on future production data.

## 24. Confusion Matrix

| Actual Sentiment | Predicted Negative | Predicted Positive |
|---|---:|---:|
| Negative | 176 | 23 |
| Positive | 49 | 149 |

True Negatives: 176.

False Positives: 23.

False Negatives: 49.

True Positives: 149.

Total test predictions:

176 + 23 + 49 + 149 = 397.

## 25. Independent Accuracy Verification

Correct predictions:

176 + 149 = 325.

Incorrect predictions:

23 + 49 = 72.

Accuracy:

325 / 397 × 100 = approximately 81.86%.

The independently calculated accuracy agrees with the reported machine learning accuracy.

## 26. Error Analysis

The selected model incorrectly classified 72 reviews.

The workflow exports misclassified reviews for subsequent investigation.

False negatives were more frequent than false positives in this test dataset.

Potential explanations include ambiguous wording, sarcasm, mixed sentiment and limitations in the learned vocabulary.

These are possible explanations rather than individually verified causes of the observed errors.

## 27. ROC AUC Analysis

The selected model achieved a ROC AUC of 0.9078.

This indicates that the model demonstrated useful discrimination between positive and negative reviews across classification thresholds.

ROC AUC is not equivalent to classification accuracy.

## 28. Feature Interpretation

The project extracts textual feature weights from the selected Logistic Regression model.

Positive and negative word associations are exported and visualised.

These associations represent learned statistical relationships and should not be interpreted as universal sentiment rules or causal relationships.

## 29. NLP Application Demonstration

The trained model was applied to eight newly written feedback examples.

The demonstration includes:

- Positive feedback.
- Negative feedback.
- Product complaints.
- Customer service experiences.
- Ambiguous feedback.
- Neutral-style statements.

The application produces predicted sentiment and model probabilities.

These examples are illustrative and are separate from the held-out benchmark evaluation.

## 30. Confidence-Based Review Flag

An illustrative confidence threshold of 0.65 was implemented.

Predictions below this threshold are flagged for recommended human review.

The threshold has not been independently calibrated or optimised.

The model does not contain a separate neutral sentiment classifier.

## 31. Visualisation Deliverables

The project generates 12 PNG visualisations:

1. Sentiment Distribution.
2. Sentiment by Source.
3. Review Length Distribution.
4. Train-Test Split.
5. Cross-Validation Comparison.
6. Model Test Comparison.
7. Confusion Matrix.
8. ROC Curves.
9. Positive Word Associations.
10. Negative Word Associations.
11. Source Performance.
12. Prediction Probabilities.

## 32. Analytical Output Files

The project generates 17 CSV analytical files:

- Data_Quality_Report.csv
- Cleaned_Sentiment_Data.csv
- Sentiment_Distribution.csv
- Source_Sentiment_Distribution.csv
- Text_Length_Statistics.csv
- Train_Test_Split.csv
- Cross_Validation_Results.csv
- Model_Test_Results.csv
- Confusion_Matrix.csv
- Test_Predictions.csv
- Misclassified_Reviews.csv
- Source_Performance.csv
- Sentiment_Feature_Weights.csv
- New_Feedback_Demonstration.csv
- Selected_Model_Metrics.csv
- Numerical_Validation.csv
- Execution_Time.csv

## 33. Documentation Outputs

Four text reports are generated:

- Classification_Report.txt
- Dataset_Source.txt
- NLP_Methodology.txt
- Model_Performance_Report.txt

These reports document the analytical methodology, dataset provenance, model performance and limitations.

## 34. Numerical Validation

All 24 implemented numerical validation tests passed.

Validation includes:

- Original dataset count.
- Review source count.
- Valid sentiment labels.
- Data cleaning reconciliation.
- Unique normalised review text.
- Missing and empty text checks.
- Training and testing reconciliation.
- Review identifier overlap checks.
- Identical text overlap checks.
- Candidate model count.
- Training cross-validation model selection.
- Prediction count.
- Confusion matrix reconciliation.
- Independent accuracy calculation.
- Independent macro precision calculation.
- Independent macro recall calculation.
- Independent macro F1 calculation.
- Probability range checks.
- Misclassification reconciliation.
- Source performance reconciliation.
- ROC AUC range.
- Demonstration prediction count.
- Demonstration probability reconciliation.

Passing these checks confirms the implemented numerical consistency tests, rather than proving that the model is free from all possible errors.

## 35. Model Persistence

The trained TF-IDF and classification pipeline was saved as:

Selected_Sentiment_Model.joblib

The saved model was reloaded and successfully reproduced its original held-out test predictions and probabilities.

Saved model verification: PASSED.

Only trusted Joblib model files should be loaded.

## 36. Project File Organisation

Main Python script:

ML_Customer_Feedback_Sentiment_Analysis.py

README documentation:

README_ML_Customer_Feedback_Sentiment_Analysis.md

Results directory:

ML_Customer_Sentiment_Results

The script and results directory are located in the Lenovo Documents folder.

The original datasets are located in the extracted sentiment labelled sentences folder within Downloads.

## 37. Reproduction Instructions

1. Download the Sentiment Labelled Sentences dataset from UCI.
2. Extract the downloaded ZIP archive.
3. Ensure the Amazon and Yelp text files are available.
4. Install the required Python libraries if necessary.
5. Open the project Python script in Spyder.
6. Adjust the SOURCE and OUTPUT paths if using a different computer or folder structure.
7. Run the complete Python script.
8. Review the generated performance report and numerical validation results.

The random seed is fixed at 42 to support reproducibility.

Results and execution times may vary across software versions and computing environments.

## 38. Execution Performance

Recorded script execution time: 4.10 seconds.

Total output files: 34.

Output composition:

- 12 PNG visualisations.
- 17 CSV analytical reports.
- 4 text reports.
- 1 saved machine learning model.

The recorded execution time represents the script runtime, not the total project development duration.

## 39. Potential Business Applications

Potential applications include:

- Customer feedback monitoring.
- Product review classification.
- Customer service quality analysis.
- Complaint prioritisation.
- Customer experience reporting.
- Identification of recurring negative feedback.
- Support for manual review workflows.

These are illustrative business applications.

The project has not been deployed or independently evaluated within a commercial organisation.

## 40. Ethical Considerations

Automated sentiment predictions should support rather than replace human judgement.

Customer feedback may contain ambiguous language, cultural expressions or personal information.

Organisations should consider privacy, fairness, transparency and appropriate human oversight before implementing automated feedback classification.

Dataset attribution and redistribution conditions must be reviewed before public portfolio publication.

## 41. Project Limitations

- The dataset is a relatively small historical benchmark.
- Only positive and negative sentiment categories are supported.
- Neutral sentiment is not a trained category.
- Near-duplicate reviews may remain.
- Sarcasm and mixed sentiment may be misclassified.
- The model probabilities have not been calibrated.
- The confidence threshold is illustrative.
- No independent production dataset was evaluated.
- Performance may differ across industries, languages and customer populations.

## 42. Future Improvements

Potential future developments include:

- Expanding the dataset with appropriately licensed reviews.
- Adding independently labelled neutral sentiment.
- Comparing alternative NLP models.
- Evaluating transformer-based language models.
- Implementing probability calibration.
- Conducting external validation.
- Investigating misclassification patterns.
- Developing an interactive sentiment analysis interface.
- Monitoring model performance over time.

These improvements represent proposed future work and were not implemented in the current project.

## 43. AI-Assisted Development Disclosure

ChatGPT was used to assist with project planning, Python code generation, analytical methodology and README documentation.

The project was executed in Spyder on the local Windows computer.

Console screenshots were used to confirm successful execution, dataset reconciliation, model selection, numerical results and output file count.

The initial 21-record feedback dataset was rejected in favour of a larger real-world benchmark.

No specific AI-generated coding failure was observed during the successful execution shown in the console.

The project documentation distinguishes measured results from illustrative applications and proposed future improvements.

Academic rules governing AI-assisted development must be reviewed before submission.

## 44. Conclusion

The Customer Feedback Sentiment Analysis project demonstrates a complete educational NLP classification workflow using real-world customer reviews.

The original dataset contained 2,000 Amazon and Yelp reviews.

After removing 17 duplicate reviews, 1,983 records remained.

Logistic Regression was selected using training cross-validation.

The selected model achieved:

- Accuracy: 81.86%.
- Macro Precision: 82.43%.
- Macro Recall: 81.85%.
- Macro F1: 81.78%.
- ROC AUC: 90.78%.

The model correctly classified 325 of 397 held-out test reviews.

All 24 implemented numerical validation tests passed.

The saved model successfully reproduced its original test predictions.

The analytical workflow generated 34 output files with a recorded execution time of 4.10 seconds.

## 45. Project Status

Python script development, dataset acquisition, text preprocessing, NLP feature extraction, model training, cross-validation, held-out testing, numerical validation, visualisation generation and model persistence have been completed.

The Python console displayed:

ALL NUMERICAL VALIDATION TESTS PASSED

MACHINE LEARNING PROJECT COMPLETED SUCCESSFULLY

This project represents the Natural Language Processing application requirement and the fifth overall project within the Machine Learning portfolio.

Final portfolio packaging, dataset redistribution checks, academic requirements review and submission remain outstanding.

END OF README