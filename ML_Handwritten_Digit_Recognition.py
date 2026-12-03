
# ============================================================
# MACHINE LEARNING PROJECT 6
# HANDWRITTEN DIGIT RECOGNITION
# Category: AI Application - Computer Vision
# Dataset: Scikit-learn Handwritten Digits
# ============================================================

import time
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import sklearn

from sklearn.datasets import load_digits

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.decomposition import PCA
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
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay,
    roc_auc_score,
    roc_curve
)

START = time.perf_counter()
SEED = 42

OUTPUT = (
    Path.home()
    / "Documents"
    / "ML_Handwritten_Digit_Results"
)

OUTPUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "font.size": 11,
    "axes.titlesize": 14
})

print("=" * 65)
print("HANDWRITTEN DIGIT RECOGNITION")
print("COMPUTER VISION APPLICATION")
print("=" * 65)

# ============================================================
# 1. DATASET ACQUISITION
# ============================================================

digits = load_digits()

X = digits.data.astype(float)
y = digits.target.astype(int)
images = digits.images

labels = np.arange(10)

feature_names = [
    f"Pixel_{i:02d}"
    for i in range(64)
]

data = pd.DataFrame(
    X,
    columns=feature_names
)

data.insert(
    0,
    "Image_ID",
    np.arange(len(y))
)

data["Digit"] = y

assert X.shape == (1797, 64)
assert images.shape == (1797, 8, 8)
assert set(y) == set(labels)

print("\nTotal images:", len(y))
print("Image dimensions: 8 x 8")
print("Pixel features:", X.shape[1])
print("Digit classes:", len(labels))

# ============================================================
# 2. DATA QUALITY ASSESSMENT
# ============================================================

missing_pixels = int(
    np.isnan(X).sum()
)

duplicate_pixels = int(
    data.duplicated(
        subset=feature_names
    ).sum()
)

quality = pd.DataFrame({
    "Metric": [
        "Total_Images",
        "Pixel_Features",
        "Digit_Classes",
        "Missing_Pixels",
        "Duplicate_Pixel_Patterns",
        "Minimum_Pixel_Value",
        "Maximum_Pixel_Value"
    ],
    "Value": [
        len(y),
        X.shape[1],
        len(labels),
        missing_pixels,
        duplicate_pixels,
        X.min(),
        X.max()
    ]
})

quality.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

data.to_csv(
    OUTPUT / "Digit_Dataset.csv",
    index=False
)

data[feature_names].describe().to_csv(
    OUTPUT / "Pixel_Statistics.csv"
)

print("\nDATA QUALITY")
print(quality.to_string(index=False))

# ============================================================
# 3. DUPLICATE IMAGE HANDLING
# ============================================================

# Remove identical pixel patterns before splitting.
# Exclude conflicting labels for identical images.

conflict_counts = data.groupby(
    feature_names
)["Digit"].transform("nunique")

conflict_mask = conflict_counts > 1

conflicting_rows = int(
    conflict_mask.sum()
)

clean = data[
    ~conflict_mask
].copy()

before_dedup = len(clean)

clean = clean.drop_duplicates(
    subset=feature_names
).reset_index(drop=True)

duplicates_removed = (
    before_dedup - len(clean)
)

X_clean = clean[
    feature_names
].to_numpy()

y_clean = clean[
    "Digit"
].to_numpy()

clean_ids = clean[
    "Image_ID"
].to_numpy()

clean.to_csv(
    OUTPUT / "Cleaned_Digit_Dataset.csv",
    index=False
)

pd.DataFrame({
    "Metric": [
        "Original_Images",
        "Conflicting_Rows_Removed",
        "Duplicate_Rows_Removed",
        "Clean_Images"
    ],
    "Value": [
        len(data),
        conflicting_rows,
        duplicates_removed,
        len(clean)
    ]
}).to_csv(
    OUTPUT / "Cleaning_Reconciliation.csv",
    index=False
)

# ============================================================
# 4. CLASS DISTRIBUTION
# ============================================================

class_counts = (
    clean["Digit"]
    .value_counts()
    .sort_index()
)

class_counts.to_csv(
    OUTPUT / "Digit_Class_Distribution.csv",
    header=["Images"]
)

# ============================================================
# 5. STRATIFIED TRAIN-TEST SPLIT
# ============================================================

train_idx, test_idx = train_test_split(
    np.arange(len(clean)),
    test_size=0.20,
    random_state=SEED,
    stratify=y_clean
)

X_train = X_clean[train_idx]
X_test = X_clean[test_idx]

y_train = y_clean[train_idx]
y_test = y_clean[test_idx]

train_ids = clean_ids[train_idx]
test_ids = clean_ids[test_idx]

split_report = pd.DataFrame({
    "Partition": [
        "Training",
        "Testing"
    ],
    "Images": [
        len(y_train),
        len(y_test)
    ]
})

split_report.to_csv(
    OUTPUT / "Train_Test_Split.csv",
    index=False
)

pd.DataFrame({
    "Digit": labels,
    "Training": np.bincount(
        y_train,
        minlength=10
    ),
    "Testing": np.bincount(
        y_test,
        minlength=10
    )
}).to_csv(
    OUTPUT / "Class_Split_Distribution.csv",
    index=False
)

print("\nTraining images:", len(y_train))
print("Testing images:", len(y_test))

# ============================================================
# 6. CANDIDATE CLASSIFICATION MODELS
# ============================================================

models = {
    "Dummy Baseline": DummyClassifier(
        strategy="prior"
    ),

    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            max_iter=3000,
            random_state=SEED
        ))
    ]),

    "Random Forest": RandomForestClassifier(
        n_estimators=150,
        random_state=SEED,
        n_jobs=1
    ),

    "Support Vector Machine": Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", SVC(
            kernel="rbf",
            C=10,
            gamma="scale",
            probability=True,
            random_state=SEED
        ))
    ]),

    "K-Nearest Neighbours": Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", KNeighborsClassifier(
            n_neighbors=5
        ))
    ])
}

# ============================================================
# 7. TRAINING CROSS-VALIDATION
# ============================================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=SEED
)

scoring = {
    "accuracy": "accuracy",
    "f1": "f1_macro"
}

cv_rows = []

for name, candidate in models.items():

    scores = cross_validate(
        candidate,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=1,
        error_score="raise"
    )

    cv_rows.append({
        "Model": name,
        "CV_Accuracy": scores[
            "test_accuracy"
        ].mean(),
        "CV_F1_Macro": scores[
            "test_f1"
        ].mean(),
        "CV_F1_Std": scores[
            "test_f1"
        ].std()
    })

    print(
        "Cross-validation completed:",
        name
    )

cv_results = pd.DataFrame(
    cv_rows
).sort_values(
    "CV_F1_Macro",
    ascending=False
).reset_index(drop=True)

cv_results.to_csv(
    OUTPUT / "Cross_Validation_Results.csv",
    index=False
)

best_name = str(
    cv_results.iloc[0]["Model"]
)

print("\nSelected model:", best_name)

# ============================================================
# 8. HELD-OUT TEST EVALUATION
# ============================================================

test_rows = []
predictions = {}
probabilities = {}

for name, candidate in models.items():

    candidate.fit(
        X_train,
        y_train
    )

    predicted = candidate.predict(
        X_test
    )

    probability = candidate.predict_proba(
        X_test
    )

    predictions[name] = predicted
    probabilities[name] = probability

    test_rows.append({
        "Model": name,
        "Accuracy": accuracy_score(
            y_test, predicted
        ),
        "Precision_Macro": precision_score(
            y_test,
            predicted,
            average="macro",
            zero_division=0
        ),
        "Recall_Macro": recall_score(
            y_test,
            predicted,
            average="macro",
            zero_division=0
        ),
        "F1_Macro": f1_score(
            y_test,
            predicted,
            average="macro",
            zero_division=0
        ),
        "ROC_AUC_OVR": roc_auc_score(
            y_test,
            probability,
            multi_class="ovr",
            average="macro",
            labels=labels
        )
    })

test_results = pd.DataFrame(
    test_rows
)

test_results.to_csv(
    OUTPUT / "Model_Test_Results.csv",
    index=False
)

model = models[best_name]

y_pred = predictions[best_name]
y_prob = probabilities[best_name]

accuracy = accuracy_score(
    y_test, y_pred
)

precision = precision_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

auc = roc_auc_score(
    y_test,
    y_prob,
    multi_class="ovr",
    average="macro",
    labels=labels
)

baseline_accuracy = accuracy_score(
    y_test,
    predictions["Dummy Baseline"]
)

# ============================================================
# 9. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

pd.DataFrame(
    cm,
    index=[
        f"Actual_{i}"
        for i in labels
    ],
    columns=[
        f"Predicted_{i}"
        for i in labels
    ]
).to_csv(
    OUTPUT / "Confusion_Matrix.csv"
)

classification = classification_report(
    y_test,
    y_pred,
    labels=labels,
    zero_division=0
)

(OUTPUT / "Classification_Report.txt").write_text(
    classification,
    encoding="utf-8"
)

class_report = classification_report(
    y_test,
    y_pred,
    labels=labels,
    output_dict=True,
    zero_division=0
)

pd.DataFrame(
    class_report
).transpose().to_csv(
    OUTPUT / "Classification_Report.csv"
)

# ============================================================
# 10. PREDICTION AND ERROR ANALYSIS
# ============================================================

prediction_report = pd.DataFrame({
    "Image_ID": test_ids,
    "Actual_Digit": y_test,
    "Predicted_Digit": y_pred,
    "Maximum_Model_Probability":
        y_prob.max(axis=1),
    "Correct": y_test == y_pred
})

for digit in labels:

    prediction_report[
        f"Probability_{digit}"
    ] = y_prob[:, digit]

prediction_report.to_csv(
    OUTPUT / "Test_Predictions.csv",
    index=False
)

errors = prediction_report[
    ~prediction_report["Correct"]
].copy()

errors.to_csv(
    OUTPUT / "Misclassified_Digits.csv",
    index=False
)

correct_count = int(
    (y_test == y_pred).sum()
)

error_count = len(errors)

per_class = pd.DataFrame({
    "Digit": labels,
    "Test_Images": cm.sum(axis=1),
    "Correct": np.diag(cm),
    "Incorrect": (
        cm.sum(axis=1)
        - np.diag(cm)
    ),
    "Recall": (
        np.diag(cm)
        / cm.sum(axis=1)
    )
})

per_class.to_csv(
    OUTPUT / "Per_Digit_Performance.csv",
    index=False
)

# ============================================================
# 11. PRINCIPAL COMPONENT ANALYSIS
# ============================================================

# PCA is fitted using training images only.
# Used for visualisation, not model selection.

pca = PCA(
    n_components=2,
    random_state=SEED
)

train_pca = pca.fit_transform(
    X_train
)

test_pca = pca.transform(
    X_test
)

pca_variance = float(
    pca.explained_variance_ratio_.sum()
)

pd.DataFrame({
    "Image_ID": test_ids,
    "PC1": test_pca[:, 0],
    "PC2": test_pca[:, 1],
    "Actual_Digit": y_test,
    "Predicted_Digit": y_pred
}).to_csv(
    OUTPUT / "PCA_Test_Projection.csv",
    index=False
)

pd.DataFrame({
    "Component": [
        "PC1",
        "PC2"
    ],
    "Explained_Variance":
        pca.explained_variance_ratio_
}).to_csv(
    OUTPUT / "PCA_Explained_Variance.csv",
    index=False
)

# ============================================================
# 12. RANDOM FOREST PIXEL IMPORTANCE
# ============================================================

# Importance belongs to the Random Forest candidate,
# regardless of which model was selected.

forest = models["Random Forest"]

importance = pd.DataFrame({
    "Pixel": feature_names,
    "Importance":
        forest.feature_importances_
}).sort_values(
    "Importance",
    ascending=False
)

importance.to_csv(
    OUTPUT / "Random_Forest_Pixel_Importance.csv",
    index=False
)

# ============================================================
# 13. COMPUTER VISION DEMONSTRATION
# ============================================================

# Select one held-out image per digit.
# These are demonstration examples, not new test data.

demo_indices = [
    np.flatnonzero(
        y_test == digit
    )[0]
    for digit in labels
]

demo_X = X_test[demo_indices]

demo_predictions = model.predict(
    demo_X
)

demo_probabilities = model.predict_proba(
    demo_X
)

demo = pd.DataFrame({
    "Image_ID": test_ids[demo_indices],
    "Actual_Digit": y_test[demo_indices],
    "Predicted_Digit": demo_predictions,
    "Maximum_Model_Probability":
        demo_probabilities.max(axis=1)
})

demo["Correct"] = (
    demo["Actual_Digit"]
    == demo["Predicted_Digit"]
)

demo.to_csv(
    OUTPUT / "Digit_Recognition_Demonstration.csv",
    index=False
)

# ============================================================
# 14. IMAGE PREDICTION FUNCTION
# ============================================================

def recognise_digit(image):

    pixels = np.asarray(
        image,
        dtype=float
    )

    if pixels.shape != (8, 8):
        raise ValueError(
            "Expected an 8 x 8 grayscale image."
        )

    if not np.isfinite(pixels).all():
        raise ValueError(
            "Image contains invalid pixel values."
        )

    if pixels.min() < 0 or pixels.max() > 16:
        raise ValueError(
            "Pixel values must be between 0 and 16."
        )

    features = pixels.reshape(
        1, 64
    )

    predicted = int(
        model.predict(features)[0]
    )

    probability = float(
        model.predict_proba(
            features
        ).max()
    )

    return predicted, probability

example_digit, example_probability = (
    recognise_digit(
        demo_X[0].reshape(8, 8)
    )
)

# ============================================================
# 15. FINAL PERFORMANCE METRICS
# ============================================================

metrics = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision_Macro",
        "Recall_Macro",
        "F1_Macro",
        "ROC_AUC_OVR",
        "Baseline_Accuracy",
        "Correct_Predictions",
        "Incorrect_Predictions",
        "PCA_Explained_Variance"
    ],
    "Value": [
        accuracy,
        precision,
        recall,
        f1,
        auc,
        baseline_accuracy,
        correct_count,
        error_count,
        pca_variance
    ]
})

metrics.to_csv(
    OUTPUT / "Selected_Model_Metrics.csv",
    index=False
)

# ============================================================
# 16. VISUALISATION HELPER
# ============================================================

def save_chart(filename):

    plt.tight_layout()

    plt.savefig(
        OUTPUT / filename,
        dpi=160,
        bbox_inches="tight"
    )

    plt.close()

# ============================================================
# 17. SAMPLE HANDWRITTEN DIGITS
# ============================================================

fig, axes = plt.subplots(
    2, 5,
    figsize=(12, 6)
)

for digit, ax in zip(
    labels,
    axes.ravel()
):

    idx = np.flatnonzero(
        y_train == digit
    )[0]

    ax.imshow(
        X_train[idx].reshape(8, 8),
        cmap="gray_r",
        vmin=0,
        vmax=16
    )

    ax.set_title(
        f"Digit {digit}"
    )

    ax.axis("off")

fig.suptitle(
    "Sample Handwritten Digit Images"
)

save_chart(
    "01_Sample_Digit_Images.png"
)

# ============================================================
# 18. DIGIT CLASS DISTRIBUTION
# ============================================================

plt.figure()

bars = plt.bar(
    class_counts.index,
    class_counts.values,
    color="#2563eb"
)

plt.bar_label(bars)

plt.xticks(labels)
plt.xlabel("Digit")
plt.ylabel("Images")
plt.title("Digit Class Distribution")

save_chart(
    "02_Digit_Class_Distribution.png"
)

# ============================================================
# 19. TRAIN-TEST SPLIT
# ============================================================

plt.figure()

bars = plt.bar(
    split_report["Partition"],
    split_report["Images"],
    color=[
        "#2563eb",
        "#0d9488"
    ]
)

plt.bar_label(bars)

plt.title("Training and Testing Image Counts")
plt.ylabel("Images")

save_chart(
    "03_Train_Test_Split.png"
)

# ============================================================
# 20. CROSS-VALIDATION COMPARISON
# ============================================================

plt.figure()

plt.barh(
    cv_results["Model"],
    cv_results["CV_F1_Macro"],
    xerr=cv_results["CV_F1_Std"],
    color="#2563eb"
)

plt.xlim(0, 1.05)

plt.title(
    "Training Cross-Validation Comparison"
)

plt.xlabel("Mean Macro F1")

save_chart(
    "04_Cross_Validation_Comparison.png"
)

# ============================================================
# 21. MODEL TEST COMPARISON
# ============================================================

test_results.set_index("Model")[
    [
        "Accuracy",
        "F1_Macro",
        "ROC_AUC_OVR"
    ]
].plot(
    kind="bar",
    figsize=(13, 7),
    rot=20
)

plt.ylim(0, 1.05)

plt.title(
    "Held-Out Computer Vision Model Comparison"
)

plt.ylabel("Score")

save_chart(
    "05_Model_Test_Comparison.png"
)

# ============================================================
# 22. CONFUSION MATRIX VISUALISATION
# ============================================================

fig, ax = plt.subplots(
    figsize=(10, 9)
)

ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
).plot(
    ax=ax,
    cmap="Blues"
)

plt.title(
    "Digit Recognition Confusion Matrix"
)

save_chart(
    "06_Confusion_Matrix.png"
)

# ============================================================
# 23. NORMALISED CONFUSION MATRIX
# ============================================================

normalised_cm = (
    cm
    / cm.sum(
        axis=1,
        keepdims=True
    )
)

fig, ax = plt.subplots(
    figsize=(10, 9)
)

ConfusionMatrixDisplay(
    confusion_matrix=normalised_cm,
    display_labels=labels
).plot(
    ax=ax,
    cmap="Blues",
    values_format=".2f"
)

plt.title(
    "Normalised Digit Confusion Matrix"
)

save_chart(
    "07_Normalised_Confusion_Matrix.png"
)

# ============================================================
# 24. PER-DIGIT RECALL
# ============================================================

plt.figure()

bars = plt.bar(
    per_class["Digit"],
    per_class["Recall"] * 100,
    color="#0d9488"
)

plt.bar_label(
    bars,
    fmt="%.1f%%"
)

plt.xticks(labels)
plt.ylim(0, 110)

plt.title("Recognition Recall by Digit")
plt.xlabel("Actual Digit")
plt.ylabel("Recall Percentage")

save_chart(
    "08_Per_Digit_Recall.png"
)

# ============================================================
# 25. CORRECT AND INCORRECT PREDICTIONS
# ============================================================

plt.figure()

bars = plt.bar(
    [
        "Correct",
        "Incorrect"
    ],
    [
        correct_count,
        error_count
    ],
    color=[
        "#0d9488",
        "#dc2626"
    ]
)

plt.bar_label(bars)

plt.title("Correct and Incorrect Predictions")
plt.ylabel("Test Images")

save_chart(
    "09_Prediction_Outcome.png"
)

# ============================================================
# 26. PCA IMAGE PROJECTION
# ============================================================

plt.figure(
    figsize=(11, 8)
)

for digit in labels:

    mask = y_test == digit

    plt.scatter(
        test_pca[mask, 0],
        test_pca[mask, 1],
        label=str(digit),
        alpha=0.75,
        s=30
    )

plt.title(
    "PCA Projection of Held-Out Digit Images"
)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend(
    title="Digit",
    ncol=2
)

save_chart(
    "10_PCA_Digit_Projection.png"
)

# ============================================================
# 27. PIXEL IMPORTANCE HEATMAP
# ============================================================

plt.figure(
    figsize=(8, 7)
)

plt.imshow(
    forest.feature_importances_.reshape(
        8, 8
    ),
    cmap="viridis"
)

plt.colorbar(
    label="Feature Importance"
)

plt.title(
    "Random Forest Pixel Importance"
)

plt.xlabel("Pixel Column")
plt.ylabel("Pixel Row")

save_chart(
    "11_Pixel_Importance_Heatmap.png"
)

# ============================================================
# 28. AVERAGE IMAGE PER DIGIT
# ============================================================

fig, axes = plt.subplots(
    2, 5,
    figsize=(12, 6)
)

for digit, ax in zip(
    labels,
    axes.ravel()
):

    average_image = X_train[
        y_train == digit
    ].mean(
        axis=0
    ).reshape(8, 8)

    ax.imshow(
        average_image,
        cmap="gray_r",
        vmin=0,
        vmax=16
    )

    ax.set_title(
        f"Digit {digit}"
    )

    ax.axis("off")

fig.suptitle(
    "Average Training Image by Digit"
)

save_chart(
    "12_Average_Digit_Images.png"
)

# ============================================================
# 29. COMPUTER VISION DEMONSTRATION CHART
# ============================================================

fig, axes = plt.subplots(
    2, 5,
    figsize=(13, 7)
)

for i, ax in enumerate(
    axes.ravel()
):

    ax.imshow(
        demo_X[i].reshape(8, 8),
        cmap="gray_r",
        vmin=0,
        vmax=16
    )

    actual = int(
        y_test[demo_indices[i]]
    )

    predicted = int(
        demo_predictions[i]
    )

    ax.set_title(
        f"Actual: {actual}\n"
        f"Predicted: {predicted}",
        color=(
            "green"
            if actual == predicted
            else "red"
        )
    )

    ax.axis("off")

fig.suptitle(
    "Handwritten Digit Recognition Demonstration"
)

save_chart(
    "13_Digit_Recognition_Demonstration.png"
)

# ============================================================
# 30. MISCLASSIFIED IMAGE GALLERY
# ============================================================

wrong_indices = np.flatnonzero(
    y_test != y_pred
)

fig, axes = plt.subplots(
    3, 4,
    figsize=(12, 9)
)

for ax in axes.ravel():

    ax.axis("off")

for idx, ax in zip(
    wrong_indices[:12],
    axes.ravel()
):

    ax.imshow(
        X_test[idx].reshape(8, 8),
        cmap="gray_r",
        vmin=0,
        vmax=16
    )

    ax.set_title(
        f"Actual: {y_test[idx]}\n"
        f"Predicted: {y_pred[idx]}",
        color="red"
    )

if len(wrong_indices) == 0:

    fig.text(
        0.5,
        0.5,
        "No misclassified test images",
        ha="center"
    )

fig.suptitle(
    "Misclassified Handwritten Digits"
)

save_chart(
    "14_Misclassified_Digits.png"
)

# ============================================================
# 31. MULTICLASS ROC CURVES
# ============================================================

plt.figure(
    figsize=(11, 8)
)

for digit in labels:

    binary_target = (
        y_test == digit
    ).astype(int)

    fpr, tpr, _ = roc_curve(
        binary_target,
        y_prob[:, digit]
    )

    digit_auc = roc_auc_score(
        binary_target,
        y_prob[:, digit]
    )

    plt.plot(
        fpr,
        tpr,
        label=(
            f"Digit {digit}: "
            f"{digit_auc:.3f}"
        )
    )

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    color="grey"
)

plt.title(
    "One-vs-Rest ROC Curves"
)

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(
    loc="lower right",
    ncol=2
)

save_chart(
    "15_Multiclass_ROC_Curves.png"
)

# ============================================================
# 32. MODEL PROBABILITY DISTRIBUTION
# ============================================================

confidence = y_prob.max(
    axis=1
)

plt.figure()

plt.hist(
    confidence[y_test == y_pred],
    bins=15,
    alpha=0.65,
    label="Correct",
    color="#0d9488"
)

if error_count > 0:

    plt.hist(
        confidence[y_test != y_pred],
        bins=15,
        alpha=0.65,
        label="Incorrect",
        color="#dc2626"
    )

plt.title(
    "Maximum Model Probability Distribution"
)

plt.xlabel("Maximum Model Probability")
plt.ylabel("Test Images")
plt.legend()

save_chart(
    "16_Model_Probability_Distribution.png"
)

# ============================================================
# 33. INDEPENDENT NUMERICAL VALIDATION
# ============================================================

manual_accuracy = (
    np.trace(cm)
    / cm.sum()
)

diagonal = np.diag(cm)

manual_precision = np.divide(
    diagonal,
    cm.sum(axis=0),
    out=np.zeros(
        10,
        dtype=float
    ),
    where=cm.sum(axis=0) != 0
).mean()

manual_recall = np.divide(
    diagonal,
    cm.sum(axis=1),
    out=np.zeros(
        10,
        dtype=float
    ),
    where=cm.sum(axis=1) != 0
).mean()

f1_denominator = (
    cm.sum(axis=0)
    + cm.sum(axis=1)
)

manual_f1 = np.divide(
    2 * diagonal,
    f1_denominator,
    out=np.zeros(
        10,
        dtype=float
    ),
    where=f1_denominator != 0
).mean()

train_patterns = {
    tuple(row)
    for row in X_train
}

test_patterns = {
    tuple(row)
    for row in X_test
}

checks = [
    (
        "Original dataset dimensions",
        X.shape == (1797, 64)
    ),
    (
        "Image dimensions",
        images.shape == (1797, 8, 8)
    ),
    (
        "Ten digit classes",
        set(y_clean) == set(labels)
    ),
    (
        "No missing pixels",
        missing_pixels == 0
    ),
    (
        "Finite pixel values",
        np.isfinite(X_clean).all()
    ),
    (
        "Pixel range",
        X_clean.min() >= 0
        and X_clean.max() <= 16
    ),
    (
        "Cleaning reconciliation",
        len(data) == (
            len(clean)
            + conflicting_rows
            + duplicates_removed
        )
    ),
    (
        "Unique cleaned pixel patterns",
        not clean.duplicated(
            subset=feature_names
        ).any()
    ),
    (
        "Train-test reconciliation",
        len(y_train)
        + len(y_test)
        == len(clean)
    ),
    (
        "No image ID overlap",
        set(train_ids).isdisjoint(
            test_ids
        )
    ),
    (
        "No identical pixel pattern overlap",
        train_patterns.isdisjoint(
            test_patterns
        )
    ),
    (
        "Training class coverage",
        set(y_train) == set(labels)
    ),
    (
        "Testing class coverage",
        set(y_test) == set(labels)
    ),
    (
        "Five candidate models",
        len(cv_results) == 5
    ),
    (
        "Training CV model selection",
        best_name
        == cv_results.iloc[0]["Model"]
    ),
    (
        "Prediction count",
        len(y_pred) == len(y_test)
    ),
    (
        "Valid predicted labels",
        set(y_pred).issubset(
            set(labels)
        )
    ),
    (
        "Probability dimensions",
        y_prob.shape
        == (len(y_test), 10)
    ),
    (
        "Probability range",
        np.all(
            (y_prob >= 0)
            & (y_prob <= 1)
        )
    ),
    (
        "Probability row sums",
        np.allclose(
            y_prob.sum(axis=1),
            1
        )
    ),
    (
        "Confusion matrix reconciliation",
        cm.sum() == len(y_test)
    ),
    (
        "Independent accuracy",
        np.isclose(
            accuracy,
            manual_accuracy
        )
    ),
    (
        "Independent macro precision",
        np.isclose(
            precision,
            manual_precision
        )
    ),
    (
        "Independent macro recall",
        np.isclose(
            recall,
            manual_recall
        )
    ),
    (
        "Independent macro F1",
        np.isclose(
            f1,
            manual_f1
        )
    ),
    (
        "Correct and incorrect reconciliation",
        correct_count
        + error_count
        == len(y_test)
    ),
    (
        "Per-digit reconciliation",
        per_class["Correct"].sum()
        == correct_count
    ),
    (
        "Random Forest importance sum",
        np.isclose(
            forest.feature_importances_.sum(),
            1
        )
    ),
    (
        "PCA variance range",
        0 <= pca_variance <= 1
    ),
    (
        "ROC AUC range",
        0 <= auc <= 1
    ),
    (
        "Demonstration image count",
        len(demo) == 10
    ),
    (
        "Image prediction function",
        example_digit
        == demo_predictions[0]
    )
]

validation = pd.DataFrame({
    "Validation_Test": [
        name
        for name, passed in checks
    ],
    "Status": [
        "PASS"
        if passed
        else "FAIL"
        for name, passed in checks
    ]
})

validation.to_csv(
    OUTPUT / "Numerical_Validation.csv",
    index=False
)

passed_count = int(
    validation["Status"]
    .eq("PASS")
    .sum()
)

assert all(
    passed
    for name, passed in checks
), "One or more numerical validation tests failed."

# ============================================================
# 34. MODEL PERSISTENCE
# ============================================================

model_path = (
    OUTPUT
    / "Selected_Digit_Recognition_Model.joblib"
)

joblib.dump(
    model,
    model_path
)

reloaded_model = joblib.load(
    model_path
)

assert np.array_equal(
    reloaded_model.predict(X_test),
    y_pred
)

assert np.allclose(
    reloaded_model.predict_proba(X_test),
    y_prob
)

print("\nSAVED MODEL VERIFICATION PASSED")

# ============================================================
# 35. DATASET SOURCE DOCUMENTATION
# ============================================================

source_documentation = """
DATASET SOURCE

Scikit-learn Handwritten Digits Dataset

Dataset loader:
sklearn.datasets.load_digits

Documentation:
https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html

Original dataset:
Optical Recognition of Handwritten Digits

UCI Machine Learning Repository:
https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits

The scikit-learn dataset contains 1797 images.

Each image contains 8 x 8 grayscale pixels.

Pixel values range from 0 to 16.

The target variable represents digits 0 to 9.

The dataset is a historical benchmark and is
not a newly collected production image dataset.

Dataset attribution and redistribution conditions
must be reviewed before public portfolio upload.
"""

(OUTPUT / "Dataset_Source.txt").write_text(
    source_documentation.strip(),
    encoding="utf-8"
)

# ============================================================
# 36. METHODOLOGY AND LIMITATIONS
# ============================================================

methodology = """
COMPUTER VISION METHODOLOGY

Handwritten digit images are represented using
64 grayscale pixel features.

Identical pixel patterns are removed before
the training and testing split.

Five candidate classification models are
evaluated using stratified cross-validation.

The selected model is determined by the
highest training cross-validation macro F1.

Standardisation is fitted inside the relevant
training pipelines.

Held-out test images are used for final
performance evaluation.

PCA is fitted on training images and used
for visualisation only.

The Random Forest candidate provides
pixel importance analysis.

The image prediction function accepts an
8 x 8 grayscale image with values from 0 to 16.

LIMITATIONS

The dataset is a small historical benchmark.

Images are low-resolution and preprocessed.

The model is not validated for photographs,
arbitrary image sizes or real-world documents.

Writer-independent evaluation was not performed.

Near-duplicate or visually similar images
may remain in different partitions.

The predicted probabilities have not been
independently calibrated.

The demonstration uses held-out benchmark
images rather than independently collected images.

The model is not a complete OCR system.

Educational use only.
"""

(OUTPUT / "Computer_Vision_Methodology.txt").write_text(
    methodology.strip(),
    encoding="utf-8"
)

# ============================================================
# 37. EXECUTION PERFORMANCE
# ============================================================

elapsed = time.perf_counter() - START

pd.DataFrame({
    "Metric": [
        "Execution_Seconds"
    ],
    "Value": [
        round(elapsed, 2)
    ]
}).to_csv(
    OUTPUT / "Execution_Time.csv",
    index=False
)

# ============================================================
# 38. FINAL PERFORMANCE REPORT
# ============================================================

report_lines = [
    "HANDWRITTEN DIGIT RECOGNITION",
    "COMPUTER VISION APPLICATION",
    "=" * 55,
    f"Original images: {len(data)}",
    f"Clean images: {len(clean)}",
    f"Duplicates removed: {duplicates_removed}",
    f"Conflicting rows removed: {conflicting_rows}",
    "Image dimensions: 8 x 8",
    "Pixel features: 64",
    "Digit classes: 10",
    f"Training images: {len(y_train)}",
    f"Testing images: {len(y_test)}",
    f"Selected model: {best_name}",
    "Selection: Highest training CV macro F1",
    f"Accuracy: {accuracy:.4f}",
    f"Macro precision: {precision:.4f}",
    f"Macro recall: {recall:.4f}",
    f"Macro F1: {f1:.4f}",
    f"Macro ROC AUC OVR: {auc:.4f}",
    f"Baseline accuracy: {baseline_accuracy:.4f}",
    f"Correct predictions: {correct_count}",
    f"Incorrect predictions: {error_count}",
    f"PCA explained variance: {pca_variance:.2%}",
    f"Numerical validation: "
    f"{passed_count}/{len(checks)} passed",
    "Saved model verification: PASSED",
    f"Execution time: {elapsed:.2f} seconds",
    f"Scikit-learn version: {sklearn.__version__}"
]

report = "\n".join(
    report_lines
)

(OUTPUT / "Model_Performance_Report.txt").write_text(
    report,
    encoding="utf-8"
)

# ============================================================
# 39. FINAL CONSOLE RESULTS
# ============================================================

print("\nMODEL COMPARISON")

print(
    test_results.round(4).to_string(
        index=False
    )
)

print(
    "\nALL NUMERICAL VALIDATION TESTS PASSED"
)

print("\nOutput folder:")
print(OUTPUT)

print(
    "\nFiles currently in output folder:",
    sum(
        p.is_file()
        for p in OUTPUT.iterdir()
    )
)

print("\n" + "=" * 65)
print(report)

print(
    "\nMACHINE LEARNING PROJECT "
    "COMPLETED SUCCESSFULLY"
)

# END OF MACHINE LEARNING PROJECT 6
