"""
Breast Cancer Classification Using Machine Learning
Machine Learning Portfolio - Project 1
Category: Supervised Learning - Classification
Development Date: 1 December 2026
Educational research only - not for clinical diagnosis.
"""

# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sklearn
import joblib

from pathlib import Path
from time import perf_counter

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import (
    train_test_split,
    cross_validate,
    StratifiedKFold
)

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    roc_curve,
    ConfusionMatrixDisplay,
    make_scorer
)

start_time = perf_counter()

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

# ==========================================
# 2. FILE LOCATIONS
# ==========================================

BASE = Path(__file__).resolve().parent

OUTPUT = BASE / "ML_Breast_Cancer_Results"
OUTPUT.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD DATASET
# ==========================================

data = load_breast_cancer()

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

# Original sklearn labels:
# 0 = malignant, 1 = benign
#
# Recode so malignant is the positive class.

y = pd.Series(
    (data.target == 0).astype(int),
    name="Malignant"
)

df = X.copy()
df["Malignant"] = y

print("=" * 65)
print("BREAST CANCER CLASSIFICATION")
print("=" * 65)

print("Scikit-learn version:", sklearn.__version__)
print("Total records:", len(df))
print("Predictor features:", X.shape[1])
print("Missing values:", df.isna().sum().sum())
print("Exact duplicate rows:", df.duplicated().sum())

# ==========================================
# 4. DATA QUALITY VALIDATION
# ==========================================

assert X.shape == (569, 30)
assert not X.isna().any().any()
assert np.isfinite(X.to_numpy()).all()
assert set(y.unique()) == {0, 1}
assert not df.duplicated().any()

quality_report = pd.DataFrame({
    "Feature": X.columns,
    "Missing_Values": X.isna().sum().values,
    "Data_Type": X.dtypes.astype(str).values,
    "Unique_Values": X.nunique().values
})

quality_report.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

df.describe().to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

# ==========================================
# 5. CLASS DISTRIBUTION
# ==========================================

class_distribution = pd.DataFrame({
    "Class": ["Benign", "Malignant"],
    "Records": [
        int((y == 0).sum()),
        int((y == 1).sum())
    ]
})

class_distribution["Percentage"] = (
    class_distribution["Records"]
    / len(y) * 100
)

class_distribution.to_csv(
    OUTPUT / "Class_Distribution.csv",
    index=False
)

print("\nCLASS DISTRIBUTION")
print(class_distribution.to_string(index=False))

# ==========================================
# 6. TRAIN AND TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = (
    train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )
)

assert len(X_train) + len(X_test) == len(X)

assert set(X_train.index).isdisjoint(
    X_test.index
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

split_summary = pd.DataFrame({
    "Dataset": ["Training", "Testing"],
    "Records": [len(X_train), len(X_test)],
    "Malignant": [
        int(y_train.sum()),
        int(y_test.sum())
    ],
    "Benign": [
        int((y_train == 0).sum()),
        int((y_test == 0).sum())
    ]
})

split_summary.to_csv(
    OUTPUT / "Train_Test_Split.csv",
    index=False
)

# ==========================================
# 7. MACHINE LEARNING MODELS
# ==========================================

models = {
    "Baseline": DummyClassifier(
        strategy="prior"
    ),

    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(
            max_iter=5000,
            random_state=42
        ))
    ]),

    "Random Forest": RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        n_jobs=1
    ),

    "Support Vector Machine": Pipeline([
        ("scaler", StandardScaler()),
        ("model", SVC(
            kernel="rbf",
            probability=True,
            random_state=42
        ))
    ]),

    "K-Nearest Neighbours": Pipeline([
        ("scaler", StandardScaler()),
        ("model", KNeighborsClassifier(
            n_neighbors=5
        ))
    ])
}

# Scaling is fitted inside each pipeline.
# This prevents preprocessing leakage.

# ==========================================
# 8. CROSS-VALIDATION
# ==========================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = {
    "accuracy": "accuracy",
    "precision": make_scorer(
        precision_score,
        zero_division=0
    ),
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc"
}

cv_results = []

for name, model in models.items():

    print("\nCross-validating:", name)

    scores = cross_validate(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=1,
        error_score="raise"
    )

    cv_results.append({
        "Model": name,
        "CV_Accuracy": scores[
            "test_accuracy"
        ].mean(),
        "CV_Precision": scores[
            "test_precision"
        ].mean(),
        "CV_Recall": scores[
            "test_recall"
        ].mean(),
        "CV_F1": scores[
            "test_f1"
        ].mean(),
        "CV_ROC_AUC": scores[
            "test_roc_auc"
        ].mean(),
        "CV_F1_Std": scores[
            "test_f1"
        ].std()
    })

cv_summary = pd.DataFrame(cv_results)

cv_summary = cv_summary.sort_values(
    "CV_F1",
    ascending=False
).reset_index(drop=True)

cv_summary.to_csv(
    OUTPUT / "Cross_Validation_Results.csv",
    index=False
)

# Select model using training cross-validation,
# not the held-out test results.

best_name = cv_summary.iloc[0]["Model"]

print("\nCROSS-VALIDATION RESULTS")
print(cv_summary.round(4).to_string(index=False))

print("\nSelected model:", best_name)

# ==========================================
# 9. TRAINING AND TEST EVALUATION
# ==========================================

test_results = []
predictions = {}
probabilities = {}
matrices = {}
reports = {}

for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    positive_index = list(
        model.classes_
    ).index(1)

    prob = model.predict_proba(
        X_test
    )[:, positive_index]

    predictions[name] = pred
    probabilities[name] = prob

    cm = confusion_matrix(
        y_test,
        pred,
        labels=[0, 1]
    )

    matrices[name] = cm

    tn, fp, fn, tp = cm.ravel()

    specificity = (
        tn / (tn + fp)
        if tn + fp else 0
    )

    test_results.append({
        "Model": name,
        "Accuracy": accuracy_score(
            y_test, pred
        ),
        "Precision": precision_score(
            y_test, pred,
            zero_division=0
        ),
        "Recall": recall_score(
            y_test, pred,
            zero_division=0
        ),
        "F1": f1_score(
            y_test, pred,
            zero_division=0
        ),
        "ROC_AUC": roc_auc_score(
            y_test, prob
        ),
        "Specificity": specificity,
        "True_Negatives": tn,
        "False_Positives": fp,
        "False_Negatives": fn,
        "True_Positives": tp
    })

    reports[name] = classification_report(
        y_test,
        pred,
        labels=[0, 1],
        target_names=[
            "Benign",
            "Malignant"
        ],
        zero_division=0
    )

test_summary = pd.DataFrame(test_results)

test_summary.to_csv(
    OUTPUT / "Model_Test_Results.csv",
    index=False
)

print("\nHELD-OUT TEST RESULTS")
print(test_summary.round(4).to_string(index=False))

# ==========================================
# 10. SELECTED MODEL RESULTS
# ==========================================

best_model = models[best_name]

best_predictions = predictions[best_name]

best_probabilities = probabilities[best_name]

best_metrics = test_summary.loc[
    test_summary["Model"] == best_name
].iloc[0]

best_cm = matrices[best_name]

tn, fp, fn, tp = best_cm.ravel()

best_metrics.to_frame(
    name="Value"
).to_csv(
    OUTPUT / "Selected_Model_Metrics.csv"
)

(OUTPUT / "Classification_Reports.txt").write_text(
    "\n\n".join(
        name + "\n" + report
        for name, report in reports.items()
    ),
    encoding="utf-8"
)

# ==========================================
# 11. EXPORT TEST PREDICTIONS
# ==========================================

prediction_report = pd.DataFrame({
    "Dataset_Row": X_test.index,
    "Actual_Class": y_test.to_numpy(),
    "Predicted_Class": best_predictions,
    "Malignant_Probability": best_probabilities,
    "Correct_Prediction": (
        y_test.to_numpy() == best_predictions
    )
})

prediction_report.to_csv(
    OUTPUT / "Test_Predictions.csv",
    index=False
)

# ==========================================
# 12. RANDOM FOREST FEATURE IMPORTANCE
# ==========================================

forest = models["Random Forest"]

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": forest.feature_importances_
})

importance = importance.sort_values(
    "Importance",
    ascending=False
)

importance.to_csv(
    OUTPUT / "Random_Forest_Feature_Importance.csv",
    index=False
)

# Importance describes the random forest model,
# not a proven medical causal relationship.

# ==========================================
# 13. INDEPENDENT NUMERICAL VERIFICATION
# ==========================================

manual_accuracy = (
    (tp + tn) / len(y_test)
)

manual_precision = (
    tp / (tp + fp)
    if tp + fp else 0
)

manual_recall = (
    tp / (tp + fn)
    if tp + fn else 0
)

manual_f1 = (
    2 * manual_precision * manual_recall
    / (manual_precision + manual_recall)
    if manual_precision + manual_recall
    else 0
)

manual_specificity = (
    tn / (tn + fp)
    if tn + fp else 0
)

checks = [
    (
        "Dataset dimensions",
        X.shape == (569, 30)
    ),
    (
        "Class count reconciliation",
        class_distribution["Records"].sum()
        == len(X)
    ),
    (
        "Training and testing reconciliation",
        len(X_train) + len(X_test) == len(X)
    ),
    (
        "No train-test row overlap",
        set(X_train.index).isdisjoint(
            X_test.index
        )
    ),
    (
        "Prediction count",
        len(best_predictions) == len(y_test)
    ),
    (
        "Confusion matrix reconciliation",
        best_cm.sum() == len(y_test)
    ),
    (
        "Independent accuracy",
        np.isclose(
            manual_accuracy,
            best_metrics["Accuracy"]
        )
    ),
    (
        "Independent precision",
        np.isclose(
            manual_precision,
            best_metrics["Precision"]
        )
    ),
    (
        "Independent recall",
        np.isclose(
            manual_recall,
            best_metrics["Recall"]
        )
    ),
    (
        "Independent F1",
        np.isclose(
            manual_f1,
            best_metrics["F1"]
        )
    ),
    (
        "Independent specificity",
        np.isclose(
            manual_specificity,
            best_metrics["Specificity"]
        )
    ),
    (
        "Probability range",
        np.all(
            (best_probabilities >= 0)
            & (best_probabilities <= 1)
        )
    ),
    (
        "Feature importance reconciliation",
        np.isclose(
            importance["Importance"].sum(),
            1
        )
    ),
    (
        "Prediction report reconciliation",
        prediction_report[
            "Correct_Prediction"
        ].sum() == tp + tn
    ),
    (
        "Model selected using cross-validation",
        best_name == cv_summary.iloc[0]["Model"]
    )
]

validation_report = pd.DataFrame(
    checks,
    columns=["Validation_Test", "Passed"]
)

validation_report.to_csv(
    OUTPUT / "Numerical_Validation.csv",
    index=False
)

assert validation_report["Passed"].all()

# ==========================================
# 14. VISUALISATION FUNCTION
# ==========================================

def save_chart(filename):

    plt.tight_layout()

    plt.savefig(
        OUTPUT / filename,
        dpi=200,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()

# ==========================================
# 15. CHART 1 - CLASS DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

plt.bar(
    class_distribution["Class"],
    class_distribution["Records"],
    color=["#2563EB", "#DC2626"]
)

plt.title("Breast Cancer Dataset Class Distribution")
plt.ylabel("Records")

save_chart("01_Class_Distribution.png")

# ==========================================
# 16. CHART 2 - TRAIN TEST SPLIT
# ==========================================

plt.figure(figsize=(8, 5))

plt.bar(
    ["Training", "Testing"],
    [len(X_train), len(X_test)],
    color=["#2563EB", "#0D9488"]
)

plt.title("Training and Testing Dataset Sizes")
plt.ylabel("Records")

save_chart("02_Train_Test_Split.png")

# ==========================================
# 17. CHART 3 - CROSS-VALIDATION
# ==========================================

plt.figure(figsize=(10, 6))

plt.barh(
    cv_summary["Model"],
    cv_summary["CV_F1"],
    xerr=cv_summary["CV_F1_Std"],
    color="#2563EB"
)

plt.title("Training Cross-Validation F1 Scores")
plt.xlabel("Mean F1 Score")
plt.xlim(0, 1.1)

save_chart("03_Cross_Validation_Comparison.png")

# ==========================================
# 18. CHART 4 - TEST METRICS
# ==========================================

test_summary.set_index("Model")[
    ["Accuracy", "Precision", "Recall", "F1"]
].plot(
    kind="bar",
    figsize=(12, 7)
)

plt.title("Held-Out Test Model Comparison")
plt.ylabel("Score")
plt.ylim(0, 1.1)
plt.xticks(rotation=25, ha="right")

save_chart("04_Model_Test_Comparison.png")

# ==========================================
# 19. CHART 5 - CONFUSION MATRIX
# ==========================================

fig, ax = plt.subplots(figsize=(7, 6))

display = ConfusionMatrixDisplay(
    confusion_matrix=best_cm,
    display_labels=[
        "Benign",
        "Malignant"
    ]
)

display.plot(
    ax=ax,
    cmap="Blues",
    colorbar=False
)

plt.title(
    "Confusion Matrix - " + best_name
)

save_chart("05_Selected_Model_Confusion_Matrix.png")

# ==========================================
# 20. CHART 6 - ROC CURVES
# ==========================================

plt.figure(figsize=(9, 7))

for name, prob in probabilities.items():

    fpr, tpr, thresholds = roc_curve(
        y_test,
        prob
    )

    auc = roc_auc_score(
        y_test,
        prob
    )

    plt.plot(
        fpr,
        tpr,
        label=f"{name} (AUC={auc:.3f})"
    )

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    color="grey"
)

plt.title("Receiver Operating Characteristic Curves")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(loc="lower right")

save_chart("06_ROC_Curves.png")

# ==========================================
# 21. CHART 7 - FEATURE IMPORTANCE
# ==========================================

plt.figure(figsize=(10, 7))

top_features = importance.head(10)

plt.barh(
    top_features["Feature"],
    top_features["Importance"],
    color="#0D9488"
)

plt.gca().invert_yaxis()

plt.title("Random Forest Top 10 Feature Importances")
plt.xlabel("Relative Importance")

save_chart("07_Feature_Importance.png")

# ==========================================
# 22. CHART 8 - FEATURE DISTRIBUTION
# ==========================================

plt.figure(figsize=(9, 6))

plt.hist(
    X_train.loc[
        y_train == 0,
        "mean radius"
    ],
    bins=20,
    alpha=0.65,
    label="Benign"
)

plt.hist(
    X_train.loc[
        y_train == 1,
        "mean radius"
    ],
    bins=20,
    alpha=0.65,
    label="Malignant"
)

plt.title("Training Data Mean Radius Distribution")
plt.xlabel("Mean Radius")
plt.ylabel("Frequency")
plt.legend()

save_chart("08_Feature_Distribution.png")

# ==========================================
# 23. CHART 9 - CORRELATION MATRIX
# ==========================================

correlation = X_train.corr()

correlation.to_csv(
    OUTPUT / "Training_Feature_Correlation.csv"
)

fig, ax = plt.subplots(figsize=(13, 11))

image = ax.imshow(
    correlation,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

ax.set_xticks(range(len(X.columns)))
ax.set_yticks(range(len(X.columns)))

ax.set_xticklabels(
    X.columns,
    rotation=90,
    fontsize=7
)

ax.set_yticklabels(
    X.columns,
    fontsize=7
)

ax.set_title("Training Feature Correlation Matrix")

fig.colorbar(image, ax=ax)

save_chart("09_Feature_Correlation.png")

# ==========================================
# 24. CHART 10 - PREDICTION PROBABILITIES
# ==========================================

plt.figure(figsize=(9, 6))

plt.hist(
    best_probabilities[
        y_test.to_numpy() == 0
    ],
    bins=15,
    alpha=0.65,
    label="Actual Benign"
)

plt.hist(
    best_probabilities[
        y_test.to_numpy() == 1
    ],
    bins=15,
    alpha=0.65,
    label="Actual Malignant"
)

plt.title("Selected Model Probability Distribution")
plt.xlabel("Predicted Malignant Probability")
plt.ylabel("Records")
plt.legend()

save_chart("10_Prediction_Probabilities.png")

# ==========================================
# 25. SAVE TRAINED MODEL
# ==========================================

joblib.dump(
    best_model,
    OUTPUT / "Selected_Classification_Model.joblib"
)

# Verify the saved model reproduces predictions.

reloaded_model = joblib.load(
    OUTPUT / "Selected_Classification_Model.joblib"
)

assert np.array_equal(
    reloaded_model.predict(X_test),
    best_predictions
)

# ==========================================
# 26. MODEL PERFORMANCE REPORT
# ==========================================

report_lines = [
    "BREAST CANCER CLASSIFICATION",
    "",
    f"Dataset records: {len(X)}",
    f"Predictor features: {X.shape[1]}",
    f"Benign records: {int((y == 0).sum())}",
    f"Malignant records: {int(y.sum())}",
    f"Training records: {len(X_train)}",
    f"Testing records: {len(X_test)}",
    f"Selected model: {best_name}",
    f"Accuracy: {best_metrics['Accuracy']:.4f}",
    f"Precision: {best_metrics['Precision']:.4f}",
    f"Recall: {best_metrics['Recall']:.4f}",
    f"F1 score: {best_metrics['F1']:.4f}",
    f"ROC AUC: {best_metrics['ROC_AUC']:.4f}",
    f"Specificity: {best_metrics['Specificity']:.4f}",
    f"True negatives: {tn}",
    f"False positives: {fp}",
    f"False negatives: {fn}",
    f"True positives: {tp}",
    "",
    "METHODOLOGY",
    "Five-fold stratified cross-validation.",
    "Model selection based on training CV F1.",
    "Held-out testing used for evaluation.",
    "Scaling fitted inside training pipelines.",
    "Malignant is the positive class.",
    "",
    "LIMITATIONS",
    "Small historical benchmark dataset.",
    "No external clinical validation.",
    "No assessment of population representativeness.",
    "Model probabilities are not clinical risk estimates.",
    "Feature importance does not establish causation.",
    "Test results may vary with the data split.",
    "Educational research only.",
    "Not suitable for clinical diagnosis.",
    "",
    f"Validation tests passed: "
    f"{validation_report['Passed'].sum()}/{len(checks)}",
    "Saved model prediction verification passed."
]

(OUTPUT / "Model_Performance_Report.txt").write_text(
    "\n".join(report_lines),
    encoding="utf-8"
)

# ==========================================
# 27. DATASET SOURCE DOCUMENTATION
# ==========================================

(OUTPUT / "Dataset_Source.txt").write_text(
    data.DESCR,
    encoding="utf-8"
)

# ==========================================
# 28. EXECUTION TIME
# ==========================================

elapsed = perf_counter() - start_time

pd.DataFrame({
    "Metric": ["Execution_Seconds"],
    "Value": [round(elapsed, 2)]
}).to_csv(
    OUTPUT / "Execution_Time.csv",
    index=False
)

# ==========================================
# 29. FINAL RESULTS
# ==========================================

print("\n" + "=" * 65)
print("FINAL MACHINE LEARNING RESULTS")
print("=" * 65)

print("\n".join(report_lines))

print("\nNUMERICAL VALIDATION")
print(validation_report.to_string(index=False))

print("\nALL NUMERICAL VALIDATION TESTS PASSED")

print(
    f"\nScript execution time: "
    f"{elapsed:.2f} seconds"
)

print("\nAll outputs saved to:")
print(OUTPUT)

print("\nMACHINE LEARNING PROJECT COMPLETED SUCCESSFULLY")
