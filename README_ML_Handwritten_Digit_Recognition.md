# Handwritten Digit Recognition Using Machine Learning and Computer Vision

## 1. Project Information

- Project Number: 6 of 6
- Portfolio: Machine Learning
- Category: AI Application – Computer Vision
- Project Date: 2 December 2026
- Programming Language: Python 3.14.6
- Development Environment: Spyder
- Scikit-learn Version: 1.9.0
- Operating System: Windows

## 2. Executive Summary

This project develops a computer vision application capable of recognising handwritten numerical digits from 0 to 9 using supervised machine learning classification techniques.

The project uses the Scikit-learn Handwritten Digits dataset, containing 1,797 grayscale images.

The analytical workflow includes image acquisition, data quality assessment, image preprocessing, feature representation, model comparison, cross-validation, held-out testing, visualisation, numerical validation and model persistence.

Support Vector Machine was selected based on the highest mean macro F1 score during training cross-validation.

The selected model achieved a held-out recognition accuracy of 98.06%, correctly identifying 353 of 360 testing images.

All 32 implemented numerical validation tests passed.

The workflow generated 43 output files, with a recorded execution time of 12.27 seconds.

## 3. Business Problem

Organisations frequently process documents containing handwritten numerical information.

Manual transcription can be time-consuming, particularly when large volumes of documents require processing.

Computer vision and machine learning provide opportunities to automate the recognition of numerical characters and support digital information processing.

This project demonstrates the underlying principles of automated handwritten digit recognition.

## 4. Project Objectives

- Develop a handwritten digit recognition application.
- Process grayscale image data.
- Represent images using numerical pixel features.
- Compare alternative machine learning algorithms.
- Evaluate classification performance.
- Prevent identical pixel patterns from appearing in both training and testing datasets.
- Analyse incorrect predictions.
- Visualise handwritten images and model performance.
- Implement an image prediction function.
- Save and verify the trained model.
- Document limitations and potential applications.

## 5. Dataset Source

Dataset: Scikit-learn Handwritten Digits Dataset.

Dataset loader:

sklearn.datasets.load_digits

Official documentation:

https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html

Original dataset:

Optical Recognition of Handwritten Digits.

UCI Machine Learning Repository:

https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits

The Scikit-learn dataset is a historical benchmark derived from handwritten digit recognition research.

No additional dataset download was required because the dataset is included within Scikit-learn.

## 6. Dataset Characteristics

| Characteristic | Value |
|---|---:|
| Total images | 1,797 |
| Image height | 8 pixels |
| Image width | 8 pixels |
| Pixel features | 64 |
| Classification categories | 10 |
| Minimum permitted pixel value | 0 |
| Maximum permitted pixel value | 16 |

The dataset contains grayscale representations of handwritten digits.

## 7. Target Variable

The target variable is Digit.

The possible classification categories are:

- 0
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9

This represents a multiclass classification problem.

## 8. Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Pathlib
- Python time module

These technologies support numerical processing, image representation, machine learning, visualisation and reproducibility.

## 9. Computer Vision Methodology

Computer vision enables computational analysis of visual information.

In this project, handwritten images are represented as numerical pixel arrays.

Machine learning algorithms identify statistical patterns within these pixel values and predict the corresponding digit category.

The project uses classical machine learning rather than a convolutional neural network.

This approach provides a lightweight and reproducible educational computer vision application.

## 10. Image Representation

Each handwritten image contains an 8 × 8 grayscale pixel grid.

The image is flattened into a numerical vector containing 64 features.

The machine learning algorithms use these numerical features as predictor variables.

The original two-dimensional image representation is retained for visualisation.

## 11. Data Acquisition

The dataset is loaded directly using the Scikit-learn load_digits function.

The workflow extracts:

- Numerical pixel features.
- Original image arrays.
- Digit classification labels.
- Unique image identifiers.

The dataset dimensions are checked before further processing.

## 12. Data Quality Assessment

The workflow evaluates:

- Dataset dimensions.
- Missing pixel values.
- Duplicate pixel patterns.
- Minimum and maximum pixel values.
- Valid digit categories.
- Finite numerical values.
- Conflicting labels associated with identical pixel patterns.

Data quality results are exported for documentation and verification.

## 13. Duplicate Image Handling

Identical pixel patterns are checked before the training and testing split.

The workflow is designed to exclude conflicting labels associated with identical images and remove duplicate pixel patterns.

The confirmed training and testing counts reconcile to all 1,797 original images, indicating that no records were removed during cleaning.

## 14. Data Reconciliation

Original dataset: 1,797 images.

Training dataset: 1,437 images.

Testing dataset: 360 images.

Reconciliation:

1,437 + 360 = 1,797.

The training and testing partitions account for the complete dataset.

## 15. Exploratory Data Analysis

Exploratory analysis includes:

- Digit class distribution.
- Descriptive pixel statistics.
- Sample handwritten digit images.
- Average training images by digit.
- Training and testing image distributions.

These analyses support understanding of the dataset and its visual characteristics.

## 16. Training and Testing Strategy

The dataset was divided using an approximately 80:20 stratified training and testing split.

| Partition | Images |
|---|---:|
| Training | 1,437 |
| Testing | 360 |
| Total | 1,797 |

Random seed: 42.

Stratification supports representation of all ten digit categories in both partitions.

## 17. Data Leakage Prevention

The workflow implements checks for:

- Overlapping image identifiers.
- Identical pixel patterns appearing in both partitions.
- Complete class coverage.
- Training and testing reconciliation.

Feature standardisation is incorporated into the relevant machine learning pipelines.

Principal Component Analysis is fitted using training images only.

The held-out testing dataset is not used to select the final model.

Writer-independent separation was not implemented, and visually similar images may remain across partitions.

## 18. Feature Standardisation

StandardScaler is used within the relevant classification pipelines.

Standardisation reduces differences in feature scale and supports algorithms that are sensitive to numerical feature magnitudes.

The preprocessing transformation is fitted within the training workflow.

## 19. Candidate Machine Learning Models

Five candidate models were evaluated:

1. Dummy Classifier baseline.
2. Logistic Regression.
3. Random Forest Classifier.
4. Support Vector Machine.
5. K-Nearest Neighbours.

The baseline provides a reference for assessing improvements achieved by the trained classification models.

## 20. Cross-Validation

Five-fold stratified cross-validation was performed using the training dataset.

The evaluation metrics included:

- Classification accuracy.
- Macro F1 score.
- Standard deviation of cross-validation F1 scores.

The selected model was determined using the highest mean training cross-validation macro F1 score.

## 21. Selected Model

Selected algorithm: Support Vector Machine.

Kernel: Radial Basis Function.

Regularisation parameter C: 10.

Gamma: Scale.

Probability estimation: Enabled.

The model uses a StandardScaler preprocessing pipeline.

Support Vector Machine identifies decision boundaries that separate digit categories within the numerical feature space.

## 22. Final Model Performance

| Performance Metric | Result |
|---|---:|
| Accuracy | 0.9806 |
| Macro Precision | 0.9811 |
| Macro Recall | 0.9804 |
| Macro F1 | 0.9805 |
| Macro ROC AUC OVR | 0.9995 |
| Baseline Accuracy | 0.1000 |
| Correct Predictions | 353 |
| Incorrect Predictions | 7 |

The selected model correctly recognised approximately 98.06% of the held-out handwritten digit images.

## 23. Baseline Comparison

Baseline classification accuracy: 10.00%.

Selected model accuracy: 98.06%.

Absolute improvement: approximately 88.06 percentage points.

This demonstrates substantially improved performance over the dummy classification baseline on the held-out benchmark dataset.

The result does not establish equivalent accuracy on independently collected production images.

## 24. Independent Accuracy Verification

Total testing images: 360.

Correct predictions: 353.

Incorrect predictions: 7.

Reconciliation:

353 + 7 = 360.

Accuracy calculation:

353 / 360 × 100 = approximately 98.06%.

The independently calculated accuracy agrees with the reported model accuracy.

## 25. Confusion Matrix Analysis

A multiclass confusion matrix was generated for all ten digit categories.

The confusion matrix provides information about:

- Correctly classified digits.
- Incorrectly classified digits.
- Actual digit categories.
- Predicted digit categories.
- Classification error patterns.

Both absolute-count and normalised confusion matrix visualisations were generated.

## 26. Per-Digit Performance

The workflow calculates recognition performance for each digit category.

The exported analysis includes:

- Number of testing images.
- Correct predictions.
- Incorrect predictions.
- Recall by digit.

This supports investigation of differences in recognition performance across the ten classes.

## 27. Error Analysis

Seven held-out testing images were incorrectly classified.

The error rate was approximately 1.94%.

Misclassified images were exported to an analytical report and displayed in an image gallery.

Potential causes of classification errors include:

- Similar digit shapes.
- Ambiguous handwriting.
- Low image resolution.
- Differences in writing styles.

These are possible explanations rather than independently verified causes of individual errors.

## 28. Multiclass ROC AUC

The selected model achieved a macro one-vs-rest ROC AUC of 0.9995.

One-vs-rest ROC curves were generated for each digit category.

This metric evaluates the model's ability to distinguish each digit category from the remaining categories across classification thresholds.

ROC AUC is not equivalent to classification accuracy.

## 29. Principal Component Analysis

Principal Component Analysis was used to reduce the image feature representation to two components for visualisation.

The PCA transformation was fitted using training images.

Combined explained variance: 28.50%.

The resulting visualisation provides a simplified representation of the relationships between digit categories.

PCA was not used as an input to the selected classification model.

The two-dimensional projection does not capture all original image information.

## 30. Pixel Importance Analysis

The Random Forest candidate model was used to calculate pixel feature importance.

A heatmap visualises the relative importance of the 64 pixel positions.

The feature importance results belong to the Random Forest candidate rather than the selected Support Vector Machine model.

These values represent statistical associations and do not establish causation.

## 31. Computer Vision Application Demonstration

The project demonstrates recognition using ten held-out handwritten digit images.

One testing image was selected for each digit category.

The demonstration displays:

- Original handwritten images.
- Actual digit labels.
- Predicted digit labels.
- Maximum model probabilities.
- Correct or incorrect prediction indicators.

The demonstration examples are drawn from the existing held-out testing dataset and are not an independent external evaluation.

## 32. Image Prediction Function

The project includes a function named recognise_digit.

The function accepts an 8 × 8 grayscale image array.

Input validation checks include:

- Correct image dimensions.
- Finite numerical values.
- Pixel values between 0 and 16.

The image is flattened into 64 numerical features.

The trained model returns a predicted digit and maximum model probability.

This demonstrates a reusable computer vision prediction function.

The function does not automatically resize photographs or process arbitrary image formats.

## 33. Visualisation Deliverables

The project generates 16 PNG visualisations:

1. 01_Sample_Digit_Images.png
2. 02_Digit_Class_Distribution.png
3. 03_Train_Test_Split.png
4. 04_Cross_Validation_Comparison.png
5. 05_Model_Test_Comparison.png
6. 06_Confusion_Matrix.png
7. 07_Normalised_Confusion_Matrix.png
8. 08_Per_Digit_Recall.png
9. 09_Prediction_Outcome.png
10. 10_PCA_Digit_Projection.png
11. 11_Pixel_Importance_Heatmap.png
12. 12_Average_Digit_Images.png
13. 13_Digit_Recognition_Demonstration.png
14. 14_Misclassified_Digits.png
15. 15_Multiclass_ROC_Curves.png
16. 16_Model_Probability_Distribution.png

## 34. Analytical Output Files

The script generates 22 CSV analytical files:

- Data_Quality_Report.csv
- Digit_Dataset.csv
- Pixel_Statistics.csv
- Cleaned_Digit_Dataset.csv
- Cleaning_Reconciliation.csv
- Digit_Class_Distribution.csv
- Train_Test_Split.csv
- Class_Split_Distribution.csv
- Cross_Validation_Results.csv
- Model_Test_Results.csv
- Confusion_Matrix.csv
- Classification_Report.csv
- Test_Predictions.csv
- Misclassified_Digits.csv
- Per_Digit_Performance.csv
- PCA_Test_Projection.csv
- PCA_Explained_Variance.csv
- Random_Forest_Pixel_Importance.csv
- Digit_Recognition_Demonstration.csv
- Selected_Model_Metrics.csv
- Numerical_Validation.csv
- Execution_Time.csv

## 35. Documentation Outputs

Four text reports are generated:

- Classification_Report.txt
- Dataset_Source.txt
- Computer_Vision_Methodology.txt
- Model_Performance_Report.txt

These reports document dataset provenance, classification performance, analytical methodology and project limitations.

## 36. Numerical Validation

All 32 implemented numerical validation tests passed.

The validation checks include:

1. Original dataset dimensions.
2. Image dimensions.
3. Ten digit classes.
4. No missing pixels.
5. Finite pixel values.
6. Valid pixel range.
7. Cleaning reconciliation.
8. Unique cleaned pixel patterns.
9. Training and testing reconciliation.
10. No image identifier overlap.
11. No identical pixel pattern overlap.
12. Training class coverage.
13. Testing class coverage.
14. Five candidate models.
15. Training cross-validation model selection.
16. Prediction count.
17. Valid predicted labels.
18. Probability dimensions.
19. Probability range.
20. Probability row sums.
21. Confusion matrix reconciliation.
22. Independent accuracy calculation.
23. Independent macro precision calculation.
24. Independent macro recall calculation.
25. Independent macro F1 calculation.
26. Correct and incorrect prediction reconciliation.
27. Per-digit reconciliation.
28. Random Forest importance sum.
29. PCA variance range.
30. ROC AUC range.
31. Demonstration image count.
32. Image prediction function verification.

Passing these tests confirms the implemented numerical consistency checks.

It does not establish that the application is free from all possible errors or suitable for unrestricted production deployment.

## 37. Model Persistence

The selected machine learning pipeline was saved as:

Selected_Digit_Recognition_Model.joblib

The saved model was reloaded and checked against its original held-out predictions and probabilities.

Saved model verification: PASSED.

This demonstrates successful model persistence within the development environment.

Only trusted Joblib model files should be loaded.

## 38. Project File Organisation

Main Python script:

ML_Handwritten_Digit_Recognition.py

README documentation:

README_ML_Handwritten_Digit_Recognition.md

Results directory:

ML_Handwritten_Digit_Results

The project files are located in the Documents directory on the Lenovo Windows computer.

## 39. Reproduction Instructions

1. Install Python and the required analytical libraries.
2. Open the Python script in Spyder or another compatible Python environment.
3. Confirm that Scikit-learn is installed.
4. Adjust the OUTPUT directory if required.
5. Execute the complete Python script.
6. Review the generated performance report.
7. Confirm that the numerical validation tests pass.
8. Inspect the generated charts and analytical reports.
9. Verify the saved machine learning model.

No separate dataset download is required.

The random seed is fixed at 42 to support reproducibility.

Results and execution times may vary across software versions and computing environments.

## 40. Execution Performance

Recorded script execution time: 12.27 seconds.

Confirmed total output files: 43.

Output composition based on the implemented script:

- 16 PNG visualisations.
- 22 CSV analytical reports.
- 4 text reports.
- 1 saved machine learning model.

Total:

16 + 22 + 4 + 1 = 43.

The initial expected output count of 42 was corrected to the confirmed count of 43 after execution.

The recorded execution time represents script runtime rather than total project development duration.

## 41. Potential Business Applications

Potential applications include:

- Handwritten numerical form recognition.
- Automated numerical data entry.
- Postal code recognition.
- Document digitisation.
- Inventory number recognition.
- Educational handwriting applications.
- Financial document processing.
- Optical character recognition research.

These applications are illustrative.

The current model has not been independently validated or deployed within these commercial environments.

## 42. Ethical and Operational Considerations

Automated recognition systems should include appropriate human oversight, particularly where incorrect numerical predictions could have financial or operational consequences.

Production applications should consider:

- Data privacy.
- Image quality.
- Error handling.
- Model reliability.
- Human verification.
- Dataset attribution.
- Appropriate redistribution permissions.

The model's maximum predicted probability should not be interpreted as a guaranteed measure of correctness.

## 43. Project Limitations

- The dataset is a small historical benchmark.
- Images are low-resolution and preprocessed.
- Only digits 0 to 9 are supported.
- Writer-independent evaluation was not performed.
- Visually similar images may remain across partitions.
- External production images were not evaluated.
- Arbitrary photographs and image dimensions are not supported.
- Model probabilities have not been independently calibrated.
- The application is not a complete optical character recognition system.
- The model is intended for educational use.

## 44. Future Improvements

Potential future developments include:

- Evaluating larger handwritten image datasets.
- Implementing convolutional neural networks.
- Introducing image augmentation.
- Developing automatic image resizing and normalisation.
- Conducting writer-independent validation.
- Evaluating independently collected handwritten images.
- Implementing probability calibration.
- Developing an interactive drawing interface.
- Expanding recognition to alphabetical characters.
- Integrating recognition into document processing workflows.

These improvements represent proposed future work and were not implemented in the current project.

## 45. AI-Assisted Development Disclosure

ChatGPT was used to assist with project planning, Python code generation, analytical methodology and README documentation.

The project was executed locally using Spyder on the Lenovo Windows computer.

Console screenshots were used to confirm successful execution, model selection, numerical results, validation outcomes and the output file count.

A classical machine learning approach was selected to avoid unnecessary software installations and support efficient development.

The initial expected output count of 42 was corrected to 43 using the actual console output and the script's deliverable inventory.

No specific AI-generated coding failure was observed during the successful execution shown in the console.

The reported numerical results are based on the executed project rather than hypothetical model performance.

Academic requirements governing AI-assisted development must be reviewed before submission.

## 46. Conclusion

The Handwritten Digit Recognition project demonstrates a structured educational computer vision workflow using numerical image representations and classical machine learning classification algorithms.

The dataset contained 1,797 handwritten digit images, with 64 pixel features and ten classification categories.

The training dataset contained 1,437 images, and the held-out testing dataset contained 360 images.

Support Vector Machine was selected using training cross-validation.

The selected model achieved:

- Accuracy: 98.06%.
- Macro Precision: 98.11%.
- Macro Recall: 98.04%.
- Macro F1: 98.05%.
- Macro ROC AUC OVR: 99.95%.

The model correctly recognised 353 of 360 testing images.

Seven images were incorrectly classified.

All 32 implemented numerical validation tests passed.

The saved model successfully reproduced its original testing predictions and probabilities.

The analytical workflow generated 43 output files with a recorded execution time of 12.27 seconds.

## 47. Project Status

Python script development, dataset acquisition, image representation, computer vision model training, cross-validation, held-out testing, numerical validation, visualisation generation, image prediction function development and model persistence have been completed.

The Python console displayed:

ALL NUMERICAL VALIDATION TESTS PASSED

MACHINE LEARNING PROJECT COMPLETED SUCCESSFULLY

This project represents the Computer Vision application requirement and the sixth overall project within the Machine Learning portfolio.

The six Machine Learning projects cover:

- Two Supervised Learning projects.
- Two Unsupervised Learning projects.
- One Natural Language Processing application.
- One Computer Vision application.

Final academic acceptance, documentation review, dataset redistribution checks, portfolio packaging and submission remain outstanding.

END OF README