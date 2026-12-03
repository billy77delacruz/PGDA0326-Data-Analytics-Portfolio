
# ============================================================
# MACHINE LEARNING PROJECT 5
# CUSTOMER FEEDBACK SENTIMENT ANALYSIS
# Category: AI Application - Natural Language Processing
# Dataset: UCI Sentiment Labelled Sentences
# ============================================================

import time
import re
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import sklearn

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    roc_curve,
    ConfusionMatrixDisplay
)

START = time.perf_counter()
SEED = 42

SOURCE = (
    Path.home()
    / "Downloads"
    / "sentiment+labelled+sentences"
    / "sentiment labelled sentences"
)

OUTPUT = (
    Path.home()
    / "Documents"
    / "ML_Customer_Sentiment_Results"
)

OUTPUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "font.size": 11,
    "axes.titlesize": 14
})

print("=" * 65)
print("CUSTOMER FEEDBACK SENTIMENT ANALYSIS")
print("NATURAL LANGUAGE PROCESSING")
print("=" * 65)

# ============================================================
# 1. LOAD REAL-WORLD DATASETS
# ============================================================

source_files = {
    "Amazon": "amazon_cells_labelled.txt",
    "Yelp": "yelp_labelled.txt"
}

records = []

for source, filename in source_files.items():

    path = SOURCE / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    for line in path.read_text(
        encoding="utf-8-sig"
    ).splitlines():

        if not line.strip():
            continue

        text, label = line.rsplit("\t", 1)

        records.append({
            "Source": source,
            "Feedback": text.strip(),
            "Sentiment": int(label.strip())
        })

raw = pd.DataFrame(records)

raw.insert(
    0,
    "Review_ID",
    range(1, len(raw) + 1)
)

assert len(raw) == 2000
assert set(raw["Sentiment"]) == {0, 1}

print("\nRaw reviews:", len(raw))

# ============================================================
# 2. TEXT PREPROCESSING
# ============================================================

def clean_text(text):

    text = str(text).lower()

    text = text.replace("’", "'")

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text

# Retain negation words such as not, no and never.
# Avoid aggressive stop-word removal.

data = raw.copy()

data["Clean_Text"] = data[
    "Feedback"
].map(clean_text)

empty_count = int(
    data["Clean_Text"].eq("").sum()
)

data = data[
    data["Clean_Text"].ne("")
].copy()

# ============================================================
# 3. DUPLICATE AND CONFLICTING LABEL HANDLING
# ============================================================

# Remove conflicting labels for identical normalised text.

label_counts = data.groupby(
    "Clean_Text"
)["Sentiment"].nunique()

conflicting_texts = label_counts[
    label_counts > 1
].index

conflict_mask = data[
    "Clean_Text"
].isin(conflicting_texts)

conflicting_rows = int(
    conflict_mask.sum()
)

data = data[
    ~conflict_mask
].copy()

before_dedup = len(data)

data = data.drop_duplicates(
    subset="Clean_Text"
).reset_index(drop=True)

duplicates_removed = (
    before_dedup - len(data)
)

data["Sentiment_Name"] = data[
    "Sentiment"
].map({
    0: "Negative",
    1: "Positive"
})

data["Word_Count"] = data[
    "Clean_Text"
].str.split().str.len()

data["Character_Count"] = data[
    "Clean_Text"
].str.len()

quality = pd.DataFrame({
    "Metric": [
        "Raw_Reviews",
        "Empty_Reviews_Removed",
        "Conflicting_Label_Rows_Removed",
        "Duplicate_Reviews_Removed",
        "Clean_Reviews"
    ],
    "Value": [
        len(raw),
        empty_count,
        conflicting_rows,
        duplicates_removed,
        len(data)
    ]
})

quality.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

data.to_csv(
    OUTPUT / "Cleaned_Sentiment_Data.csv",
    index=False
)

print("\nDATA QUALITY")
print(quality.to_string(index=False))

# ============================================================
# 4. EXPLORATORY DATA ANALYSIS
# ============================================================

class_counts = data[
    "Sentiment_Name"
].value_counts()

class_counts.to_csv(
    OUTPUT / "Sentiment_Distribution.csv",
    header=["Reviews"]
)

source_counts = pd.crosstab(
    data["Source"],
    data["Sentiment_Name"]
)

source_counts.to_csv(
    OUTPUT / "Source_Sentiment_Distribution.csv"
)

data.groupby("Sentiment_Name")[
    ["Word_Count", "Character_Count"]
].describe().to_csv(
    OUTPUT / "Text_Length_Statistics.csv"
)

# ============================================================
# 5. STRATIFIED TRAIN-TEST SPLIT
# ============================================================

train, test = train_test_split(
    data,
    test_size=0.20,
    random_state=SEED,
    stratify=data["Sentiment"]
)

X_train = train["Clean_Text"]
y_train = train["Sentiment"]

X_test = test["Clean_Text"]
y_test = test["Sentiment"]

split_report = pd.DataFrame({
    "Partition": ["Training", "Testing"],
    "Reviews": [len(train), len(test)],
    "Positive": [
        int(y_train.sum()),
        int(y_test.sum())
    ],
    "Negative": [
        int((y_train == 0).sum()),
        int((y_test == 0).sum())
    ]
})

split_report.to_csv(
    OUTPUT / "Train_Test_Split.csv",
    index=False
)

# ============================================================
# 6. TF-IDF FEATURE EXTRACTION
# ============================================================

def make_vectorizer():

    return TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        min_df=2,
        max_features=15000,
        sublinear_tf=True
    )

# TF-IDF is fitted inside each training fold.
# Test data is excluded from vocabulary fitting.

# ============================================================
# 7. CANDIDATE MACHINE LEARNING MODELS
# ============================================================

models = {
    "Dummy Baseline": Pipeline([
        ("tfidf", make_vectorizer()),
        ("classifier", DummyClassifier(
            strategy="prior"
        ))
    ]),

    "Logistic Regression": Pipeline([
        ("tfidf", make_vectorizer()),
        ("classifier", LogisticRegression(
            max_iter=3000,
            random_state=SEED
        ))
    ]),

    "Multinomial Naive Bayes": Pipeline([
        ("tfidf", make_vectorizer()),
        ("classifier", MultinomialNB(
            alpha=1.0
        ))
    ])
}

# ============================================================
# 8. TRAINING CROSS-VALIDATION
# ============================================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=SEED
)

scoring = {
    "accuracy": "accuracy",
    "precision": "precision_macro",
    "recall": "recall_macro",
    "f1": "f1_macro",
    "roc_auc": "roc_auc"
}

cv_rows = []

for name, pipeline in models.items():

    scores = cross_validate(
        pipeline,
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
        "CV_Precision_Macro": scores[
            "test_precision"
        ].mean(),
        "CV_Recall_Macro": scores[
            "test_recall"
        ].mean(),
        "CV_F1_Macro": scores[
            "test_f1"
        ].mean(),
        "CV_F1_Std": scores[
            "test_f1"
        ].std(),
        "CV_ROC_AUC": scores[
            "test_roc_auc"
        ].mean()
    })

    print("Cross-validation completed:", name)

cv_results = pd.DataFrame(cv_rows)

cv_results = cv_results.sort_values(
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
# 9. HELD-OUT TEST EVALUATION
# ============================================================

test_rows = []
predictions = {}
probabilities = {}

for name, pipeline in models.items():

    pipeline.fit(
        X_train,
        y_train
    )

    predicted = pipeline.predict(
        X_test
    )

    probability = pipeline.predict_proba(
        X_test
    )[:, 1]

    predictions[name] = predicted
    probabilities[name] = probability

    test_rows.append({
        "Model": name,
        "Accuracy": accuracy_score(
            y_test, predicted
        ),
        "Precision_Macro": precision_score(
            y_test, predicted,
            average="macro",
            zero_division=0
        ),
        "Recall_Macro": recall_score(
            y_test, predicted,
            average="macro",
            zero_division=0
        ),
        "F1_Macro": f1_score(
            y_test, predicted,
            average="macro",
            zero_division=0
        ),
        "ROC_AUC": roc_auc_score(
            y_test, probability
        )
    })

test_results = pd.DataFrame(
    test_rows
)

test_results.to_csv(
    OUTPUT / "Model_Test_Results.csv",
    index=False
)

# Selection was based on training cross-validation,
# not on held-out test performance.

model = models[best_name]

y_pred = predictions[best_name]
y_prob = probabilities[best_name]

accuracy = accuracy_score(
    y_test, y_pred
)

precision = precision_score(
    y_test, y_pred,
    average="macro",
    zero_division=0
)

recall = recall_score(
    y_test, y_pred,
    average="macro",
    zero_division=0
)

f1 = f1_score(
    y_test, y_pred,
    average="macro",
    zero_division=0
)

auc = roc_auc_score(
    y_test, y_prob
)

baseline_accuracy = accuracy_score(
    y_test,
    predictions["Dummy Baseline"]
)

# ============================================================
# 10. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=[0, 1]
)

tn, fp, fn, tp = cm.ravel()

pd.DataFrame(
    cm,
    index=["Actual_Negative", "Actual_Positive"],
    columns=[
        "Predicted_Negative",
        "Predicted_Positive"
    ]
).to_csv(
    OUTPUT / "Confusion_Matrix.csv"
)

classification = classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Negative", "Positive"],
    zero_division=0
)

(OUTPUT / "Classification_Report.txt").write_text(
    classification,
    encoding="utf-8"
)

# ============================================================
# 11. PREDICTION AND ERROR ANALYSIS
# ============================================================

prediction_report = test[[
    "Review_ID",
    "Source",
    "Feedback",
    "Sentiment"
]].copy()

prediction_report["Predicted_Sentiment"] = y_pred

prediction_report[
    "Positive_Probability"
] = y_prob

prediction_report["Correct"] = (
    prediction_report["Sentiment"]
    == prediction_report["Predicted_Sentiment"]
)

prediction_report.to_csv(
    OUTPUT / "Test_Predictions.csv",
    index=False
)

errors = prediction_report[
    ~prediction_report["Correct"]
]

errors.to_csv(
    OUTPUT / "Misclassified_Reviews.csv",
    index=False
)

source_performance = prediction_report.groupby(
    "Source"
).agg(
    Reviews=("Correct", "size"),
    Correct=("Correct", "sum"),
    Accuracy=("Correct", "mean")
).reset_index()

source_performance.to_csv(
    OUTPUT / "Source_Performance.csv",
    index=False
)

# ============================================================
# 12. INTERPRETABLE WORD FEATURES
# ============================================================

vectorizer = model.named_steps["tfidf"]

terms = vectorizer.get_feature_names_out()

classifier = model.named_steps[
    "classifier"
]

if hasattr(classifier, "coef_"):

    weights = classifier.coef_[0]

elif hasattr(classifier, "feature_log_prob_"):

    weights = (
        classifier.feature_log_prob_[1]
        - classifier.feature_log_prob_[0]
    )

else:

    weights = np.zeros(len(terms))

feature_weights = pd.DataFrame({
    "Term": terms,
    "Positive_Association": weights
}).sort_values(
    "Positive_Association",
    ascending=False
)

feature_weights.to_csv(
    OUTPUT / "Sentiment_Feature_Weights.csv",
    index=False
)

# ============================================================
# 13. NLP APPLICATION DEMONSTRATION
# ============================================================

# These are newly written demonstration examples.
# They are not part of the benchmark evaluation.

demo_texts = [
    "The product works perfectly and I love it.",
    "The service was terrible and very disappointing.",
    "Excellent quality and friendly staff.",
    "The battery stopped working after one day.",
    "I would definitely recommend this product.",
    "The food was cold and the service was slow.",
    "The product arrived yesterday.",
    "The service was not bad but could be better."
]

demo_clean = [
    clean_text(text)
    for text in demo_texts
]

demo_predictions = model.predict(
    demo_clean
)

demo_probabilities = model.predict_proba(
    demo_clean
)

demo = pd.DataFrame({
    "Feedback": demo_texts,
    "Predicted_Sentiment": [
        "Positive" if label == 1 else "Negative"
        for label in demo_predictions
    ],
    "Negative_Probability":
        demo_probabilities[:, 0],
    "Positive_Probability":
        demo_probabilities[:, 1]
})

demo["Confidence"] = demo_probabilities.max(
    axis=1
)

demo["Review_Recommended"] = (
    demo["Confidence"] < 0.65
)

demo.to_csv(
    OUTPUT / "New_Feedback_Demonstration.csv",
    index=False
)

# Confidence threshold is illustrative.
# It is not a validated neutral sentiment detector.

# ============================================================
# 14. FINAL METRICS
# ============================================================

metrics = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision_Macro",
        "Recall_Macro",
        "F1_Macro",
        "ROC_AUC",
        "Baseline_Accuracy",
        "True_Negative",
        "False_Positive",
        "False_Negative",
        "True_Positive"
    ],
    "Value": [
        accuracy,
        precision,
        recall,
        f1,
        auc,
        baseline_accuracy,
        tn,
        fp,
        fn,
        tp
    ]
})

metrics.to_csv(
    OUTPUT / "Selected_Model_Metrics.csv",
    index=False
)

# ============================================================
# 15. VISUALISATION HELPER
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
# 16. SENTIMENT DISTRIBUTION
# ============================================================

plt.figure()

bars = plt.bar(
    class_counts.index,
    class_counts.values,
    color=["#2563eb", "#0d9488"]
)

plt.bar_label(bars)

plt.title("Customer Feedback Sentiment Distribution")
plt.ylabel("Reviews")

save_chart("01_Sentiment_Distribution.png")

# ============================================================
# 17. SENTIMENT BY SOURCE
# ============================================================

source_counts.plot(
    kind="bar",
    rot=0
)

plt.title("Sentiment Distribution by Review Source")
plt.ylabel("Reviews")

save_chart("02_Sentiment_by_Source.png")

# ============================================================
# 18. REVIEW LENGTH DISTRIBUTION
# ============================================================

plt.figure()

for label in [0, 1]:

    subset = data[
        data["Sentiment"] == label
    ]

    plt.hist(
        subset["Word_Count"],
        bins=25,
        alpha=0.55,
        label=(
            "Positive"
            if label == 1
            else "Negative"
        )
    )

plt.title("Review Word Count Distribution")
plt.xlabel("Words per Review")
plt.ylabel("Reviews")
plt.legend()

save_chart("03_Review_Length_Distribution.png")

# ============================================================
# 19. TRAIN-TEST SPLIT
# ============================================================

plt.figure()

bars = plt.bar(
    split_report["Partition"],
    split_report["Reviews"],
    color=["#2563eb", "#0d9488"]
)

plt.bar_label(bars)

plt.title("Training and Testing Dataset Sizes")
plt.ylabel("Reviews")

save_chart("04_Train_Test_Split.png")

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

plt.xlim(0, 1)

plt.title("Training Cross-Validation Comparison")
plt.xlabel("Mean Macro F1 Score")

save_chart("05_Cross_Validation_Comparison.png")

# ============================================================
# 21. HELD-OUT MODEL COMPARISON
# ============================================================

test_results.set_index("Model")[
    ["Accuracy", "F1_Macro", "ROC_AUC"]
].plot(
    kind="bar",
    figsize=(12, 7),
    rot=15
)

plt.ylim(0, 1)

plt.title("Held-Out Test Model Comparison")
plt.ylabel("Score")

save_chart("06_Model_Test_Comparison.png")

# ============================================================
# 22. CONFUSION MATRIX VISUALISATION
# ============================================================

fig, ax = plt.subplots()

ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=[
        "Negative",
        "Positive"
    ]
).plot(
    ax=ax,
    cmap="Blues"
)

plt.title(
    "Confusion Matrix - " + best_name
)

save_chart("07_Confusion_Matrix.png")

# ============================================================
# 23. ROC CURVES
# ============================================================

plt.figure()

for name in models:

    fpr, tpr, _ = roc_curve(
        y_test,
        probabilities[name]
    )

    model_auc = roc_auc_score(
        y_test,
        probabilities[name]
    )

    plt.plot(
        fpr,
        tpr,
        label=f"{name}: {model_auc:.3f}"
    )

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    color="grey"
)

plt.title("Sentiment Classification ROC Curves")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend()

save_chart("08_ROC_Curves.png")

# ============================================================
# 24. POSITIVE WORD ASSOCIATIONS
# ============================================================

top_positive = feature_weights.head(
    15
).sort_values(
    "Positive_Association"
)

plt.figure()

plt.barh(
    top_positive["Term"],
    top_positive["Positive_Association"],
    color="#0d9488"
)

plt.title("Highest Positive Word Associations")
plt.xlabel("Model Feature Weight")

save_chart("09_Positive_Word_Associations.png")

# ============================================================
# 25. NEGATIVE WORD ASSOCIATIONS
# ============================================================

top_negative = feature_weights.tail(
    15
).sort_values(
    "Positive_Association",
    ascending=False
)

plt.figure()

plt.barh(
    top_negative["Term"],
    top_negative["Positive_Association"],
    color="#dc2626"
)

plt.title("Highest Negative Word Associations")
plt.xlabel("Model Feature Weight")

save_chart("10_Negative_Word_Associations.png")

# ============================================================
# 26. PERFORMANCE BY REVIEW SOURCE
# ============================================================

plt.figure()

bars = plt.bar(
    source_performance["Source"],
    source_performance["Accuracy"] * 100,
    color="#2563eb"
)

plt.bar_label(
    bars,
    fmt="%.1f%%"
)

plt.ylim(0, 110)

plt.title("Test Accuracy by Review Source")
plt.ylabel("Accuracy Percentage")

save_chart("11_Source_Performance.png")

# ============================================================
# 27. PREDICTED PROBABILITY DISTRIBUTION
# ============================================================

plt.figure()

for label in [0, 1]:

    mask = y_test.to_numpy() == label

    plt.hist(
        y_prob[mask],
        bins=20,
        alpha=0.55,
        label=(
            "Actual Positive"
            if label == 1
            else "Actual Negative"
        )
    )

plt.title("Predicted Positive Sentiment Probabilities")
plt.xlabel("Model Probability")
plt.ylabel("Reviews")
plt.legend()

save_chart("12_Prediction_Probabilities.png")

# ============================================================
# 28. NUMERICAL VALIDATION
# ============================================================

manual_accuracy = (
    tn + tp
) / len(test)

negative_precision = (
    tn / (tn + fn)
    if tn + fn else 0
)

positive_precision = (
    tp / (tp + fp)
    if tp + fp else 0
)

manual_precision = (
    negative_precision
    + positive_precision
) / 2

negative_recall = (
    tn / (tn + fp)
    if tn + fp else 0
)

positive_recall = (
    tp / (tp + fn)
    if tp + fn else 0
)

manual_recall = (
    negative_recall
    + positive_recall
) / 2

negative_f1 = (
    2 * tn / (2 * tn + fp + fn)
    if 2 * tn + fp + fn else 0
)

positive_f1 = (
    2 * tp / (2 * tp + fp + fn)
    if 2 * tp + fp + fn else 0
)

manual_f1 = (
    negative_f1 + positive_f1
) / 2

checks = [
    ("Raw dataset count",
     len(raw) == 2000),

    ("Two review sources",
     raw["Source"].nunique() == 2),

    ("Valid binary sentiment labels",
     set(data["Sentiment"]) == {0, 1}),

    ("Data cleaning reconciliation",
     len(raw) == (
         len(data)
         + empty_count
         + conflicting_rows
         + duplicates_removed
     )),

    ("Unique normalised review text",
     data["Clean_Text"].is_unique),

    ("No missing cleaned text",
     data["Clean_Text"].notna().all()),

    ("No empty cleaned text",
     data["Clean_Text"].ne("").all()),

    ("Train-test count reconciliation",
     len(train) + len(test) == len(data)),

    ("No train-test review ID overlap",
     set(train["Review_ID"]).isdisjoint(
         test["Review_ID"]
     )),

    ("No identical train-test text overlap",
     set(X_train).isdisjoint(X_test)),

    ("Three candidate models",
     len(cv_results) == 3),

    ("Training CV model selection",
     best_name == cv_results.iloc[0]["Model"]),

    ("Prediction count",
     len(y_pred) == len(test)),

    ("Confusion matrix reconciliation",
     cm.sum() == len(test)),

    ("Independent accuracy calculation",
     np.isclose(
         accuracy,
         manual_accuracy
     )),

    ("Independent macro precision calculation",
     np.isclose(
         precision,
         manual_precision
     )),

    ("Independent macro recall calculation",
     np.isclose(
         recall,
         manual_recall
     )),

    ("Independent macro F1 calculation",
     np.isclose(
         f1,
         manual_f1
     )),

    ("Probability range",
     np.all(
         (y_prob >= 0)
         & (y_prob <= 1)
     )),

    ("Misclassification reconciliation",
     len(errors) == fp + fn),

    ("Source performance reconciliation",
     source_performance["Reviews"].sum()
     == len(test)),

    ("ROC AUC range",
     0 <= auc <= 1),

    ("Demonstration prediction count",
     len(demo) == len(demo_texts)),

    ("Demonstration probability reconciliation",
     np.allclose(
         demo_probabilities.sum(axis=1),
         1
     ))
]

validation = pd.DataFrame({
    "Validation_Test": [
        name for name, passed in checks
    ],
    "Status": [
        "PASS" if passed else "FAIL"
        for name, passed in checks
    ]
})

validation.to_csv(
    OUTPUT / "Numerical_Validation.csv",
    index=False
)

passed_count = int(
    validation["Status"].eq("PASS").sum()
)

assert all(
    passed for name, passed in checks
), "One or more numerical validation tests failed."

# ============================================================
# 29. MODEL PERSISTENCE
# ============================================================

model_path = (
    OUTPUT / "Selected_Sentiment_Model.joblib"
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
    reloaded_model.predict_proba(
        X_test
    )[:, 1],
    y_prob
)

print("\nSAVED MODEL VERIFICATION PASSED")

# ============================================================
# 30. DATASET SOURCE DOCUMENTATION
# ============================================================

source_documentation = """
DATASET SOURCE

UCI Sentiment Labelled Sentences Dataset
Creator: Dimitrios Kotzias
Year: 2015
DOI: 10.24432/C57604

Dataset webpage:
https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences

Associated paper:
From Group to Individual Labels using Deep Features
Kotzias et al., KDD 2015.

This project uses the Amazon and Yelp subsets.
Each source originally contains 1000 labelled reviews.

Label 0 represents negative sentiment.
Label 1 represents positive sentiment.

The IMDb subset was intentionally excluded
to focus on customer and service feedback.

The dataset does not contain neutral labels.

Dataset licence and redistribution conditions
should be checked before public portfolio upload.
"""

(OUTPUT / "Dataset_Source.txt").write_text(
    source_documentation.strip(),
    encoding="utf-8"
)

# ============================================================
# 31. METHODOLOGY AND LIMITATIONS
# ============================================================

methodology = """
NATURAL LANGUAGE PROCESSING METHODOLOGY

Text normalisation includes lowercasing,
apostrophe normalisation and whitespace cleaning.

Conflicting labels for identical normalised
reviews are removed.

Duplicate normalised reviews are removed
before the train-test split.

TF-IDF unigram and bigram features are fitted
inside the training pipelines.

Three candidate models are evaluated using
five-fold stratified training cross-validation.

Model selection is based on mean macro F1.

The held-out test set is used for final evaluation.

LIMITATIONS

The dataset is a small historical benchmark.
Only positive and negative sentiment are supported.
Neutral feedback is not a trained category.
Near-duplicate reviews may remain.
Sarcasm and ambiguous language may be misclassified.
Predicted probabilities are not calibrated.
The demonstration review threshold is illustrative.
No independent production dataset was evaluated.
Educational use only.
"""

(OUTPUT / "NLP_Methodology.txt").write_text(
    methodology.strip(),
    encoding="utf-8"
)

# ============================================================
# 32. EXECUTION PERFORMANCE
# ============================================================

elapsed = time.perf_counter() - START

pd.DataFrame({
    "Metric": ["Execution_Seconds"],
    "Value": [round(elapsed, 2)]
}).to_csv(
    OUTPUT / "Execution_Time.csv",
    index=False
)

# ============================================================
# 33. FINAL PERFORMANCE REPORT
# ============================================================

report_lines = [
    "CUSTOMER FEEDBACK SENTIMENT ANALYSIS",
    "NATURAL LANGUAGE PROCESSING",
    "=" * 55,
    f"Raw reviews: {len(raw)}",
    f"Clean reviews: {len(data)}",
    f"Duplicate reviews removed: {duplicates_removed}",
    f"Conflicting rows removed: {conflicting_rows}",
    f"Empty reviews removed: {empty_count}",
    f"Training reviews: {len(train)}",
    f"Testing reviews: {len(test)}",
    f"Selected model: {best_name}",
    "Selection: Highest training CV macro F1",
    f"Accuracy: {accuracy:.4f}",
    f"Macro precision: {precision:.4f}",
    f"Macro recall: {recall:.4f}",
    f"Macro F1: {f1:.4f}",
    f"ROC AUC: {auc:.4f}",
    f"Baseline accuracy: {baseline_accuracy:.4f}",
    f"TN: {tn} | FP: {fp} | FN: {fn} | TP: {tp}",
    f"Vocabulary size: {len(terms)}",
    f"Numerical validation: "
    f"{passed_count}/{len(checks)} passed",
    "Saved model verification: PASSED",
    f"Execution time: {elapsed:.2f} seconds",
    f"Scikit-learn version: {sklearn.__version__}"
]

report = "\n".join(report_lines)

(OUTPUT / "Model_Performance_Report.txt").write_text(
    report,
    encoding="utf-8"
)

# ============================================================
# 34. FINAL CONSOLE RESULTS
# ============================================================

print("\nALL NUMERICAL VALIDATION TESTS PASSED")

print("\nOutput folder:")
print(OUTPUT)

print(
    "\nFiles currently in output folder:",
    sum(p.is_file() for p in OUTPUT.iterdir())
)

print("\n" + "=" * 65)
print(report)

print(
    "\nMACHINE LEARNING PROJECT "
    "COMPLETED SUCCESSFULLY"
)

# END OF PROJECT 5
