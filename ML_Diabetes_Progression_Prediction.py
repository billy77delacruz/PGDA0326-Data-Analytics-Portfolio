
# ============================================================
# MACHINE LEARNING PROJECT 2
# DIABETES PROGRESSION PREDICTION
# Category: Supervised Learning - Regression
# Educational use only
# ============================================================

import time
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import sklearn

from sklearn.datasets import load_diabetes
from sklearn.model_selection import (
    train_test_split,
    KFold,
    cross_validate
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

START = time.perf_counter()
SEED = 42

OUTPUT = (
    Path.home()
    / "Documents"
    / "ML_Diabetes_Progression_Results"
)

OUTPUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12
})

print("=" * 65)
print("DIABETES PROGRESSION PREDICTION")
print("SUPERVISED MACHINE LEARNING - REGRESSION")
print("=" * 65)

# ============================================================
# 1. DATASET LOADING
# ============================================================

dataset = load_diabetes(
    as_frame=True,
    scaled=False
)

X = dataset.data.copy()
y = dataset.target.copy()

data = X.copy()
data["Disease_Progression"] = y

print("\nDATASET INFORMATION")
print("Total records:", len(data))
print("Predictor features:", X.shape[1])
print("Missing values:", data.isna().sum().sum())
print("Duplicate records:", data.duplicated().sum())

# ============================================================
# 2. DATA QUALITY ASSESSMENT
# ============================================================

quality = pd.DataFrame({
    "Column": data.columns,
    "Data_Type": data.dtypes.astype(str).values,
    "Missing_Values": data.isna().sum().values,
    "Unique_Values": data.nunique().values,
    "Minimum": data.min().values,
    "Maximum": data.max().values
})

quality.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

data.describe().T.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

assert X.shape == (442, 10)
assert len(y) == 442
assert data.isna().sum().sum() == 0
assert np.isfinite(data.to_numpy()).all()

# ============================================================
# 3. TRAINING AND TESTING SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=SEED
)

split_report = pd.DataFrame({
    "Dataset": ["Training", "Testing", "Total"],
    "Records": [
        len(X_train),
        len(X_test),
        len(X)
    ]
})

split_report.to_csv(
    OUTPUT / "Train_Test_Split.csv",
    index=False
)

print("\nTRAINING AND TESTING")
print(split_report.to_string(index=False))

# ============================================================
# 4. MACHINE LEARNING MODELS
# ============================================================

models = {
    "Dummy Baseline": DummyRegressor(
        strategy="mean"
    ),

    "Linear Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LinearRegression())
    ]),

    "Ridge Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", Ridge(alpha=1.0))
    ]),

    "Random Forest": RandomForestRegressor(
        n_estimators=150,
        random_state=SEED,
        n_jobs=1
    ),

    "Gradient Boosting": GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=2,
        random_state=SEED
    )
}

# ============================================================
# 5. CROSS-VALIDATION
# ============================================================

cv = KFold(
    n_splits=5,
    shuffle=True,
    random_state=SEED
)

scoring = {
    "MAE": "neg_mean_absolute_error",
    "RMSE": "neg_root_mean_squared_error",
    "R2": "r2"
}

cv_rows = []

print("\nCROSS-VALIDATION IN PROGRESS")

for name, model in models.items():

    scores = cross_validate(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=1,
        error_score="raise"
    )

    cv_rows.append({
        "Model": name,
        "CV_MAE": -scores["test_MAE"].mean(),
        "CV_RMSE": -scores["test_RMSE"].mean(),
        "CV_RMSE_STD": scores["test_RMSE"].std(),
        "CV_R2": scores["test_R2"].mean()
    })

    print("Cross-validation completed:", name)

cv_results = pd.DataFrame(cv_rows)

cv_results = cv_results.sort_values(
    "CV_RMSE"
).reset_index(drop=True)

cv_results.to_csv(
    OUTPUT / "Cross_Validation_Results.csv",
    index=False
)

selected_name = cv_results.iloc[0]["Model"]

print("\nCROSS-VALIDATION RESULTS")
print(cv_results.round(4).to_string(index=False))
print("\nSelected model:", selected_name)

# ============================================================
# 6. HELD-OUT TEST EVALUATION
# ============================================================

test_rows = []
predictions = {}
trained_models = {}

for name, model in models.items():

    model.fit(X_train, y_train)

    predicted = model.predict(X_test)

    predictions[name] = predicted
    trained_models[name] = model

    mae = mean_absolute_error(
        y_test, predicted
    )

    mse = mean_squared_error(
        y_test, predicted
    )

    rmse = np.sqrt(mse)

    r2 = r2_score(
        y_test, predicted
    )

    test_rows.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2": r2
    })

test_results = pd.DataFrame(test_rows)

test_results.to_csv(
    OUTPUT / "Model_Test_Results.csv",
    index=False
)

selected_model = trained_models[selected_name]
selected_predictions = predictions[selected_name]

selected_metrics = test_results.loc[
    test_results["Model"] == selected_name
].copy()

selected_metrics.to_csv(
    OUTPUT / "Selected_Model_Metrics.csv",
    index=False
)

mae = selected_metrics["MAE"].iloc[0]
mse = selected_metrics["MSE"].iloc[0]
rmse = selected_metrics["RMSE"].iloc[0]
r2 = selected_metrics["R2"].iloc[0]

# ============================================================
# 7. PREDICTION AND RESIDUAL ANALYSIS
# ============================================================

actual = y_test.to_numpy()
residuals = actual - selected_predictions

prediction_report = pd.DataFrame({
    "Original_Row_Index": X_test.index,
    "Actual_Progression": actual,
    "Predicted_Progression": selected_predictions,
    "Residual": residuals,
    "Absolute_Error": np.abs(residuals),
    "Squared_Error": residuals ** 2
})

prediction_report.to_csv(
    OUTPUT / "Test_Predictions.csv",
    index=False
)

residual_summary = pd.DataFrame({
    "Metric": [
        "Mean_Residual",
        "Residual_Standard_Deviation",
        "Minimum_Residual",
        "Maximum_Residual",
        "Median_Absolute_Error"
    ],
    "Value": [
        residuals.mean(),
        residuals.std(),
        residuals.min(),
        residuals.max(),
        np.median(np.abs(residuals))
    ]
})

residual_summary.to_csv(
    OUTPUT / "Residual_Summary.csv",
    index=False
)

# ============================================================
# 8. BASELINE COMPARISON
# ============================================================

baseline_rmse = test_results.loc[
    test_results["Model"] == "Dummy Baseline",
    "RMSE"
].iloc[0]

improvement = (
    (baseline_rmse - rmse)
    / baseline_rmse
    * 100
)

baseline_report = pd.DataFrame({
    "Metric": [
        "Baseline_RMSE",
        "Selected_Model_RMSE",
        "RMSE_Reduction_Percent"
    ],
    "Value": [
        baseline_rmse,
        rmse,
        improvement
    ]
})

baseline_report.to_csv(
    OUTPUT / "Baseline_Comparison.csv",
    index=False
)

# ============================================================
# 9. FEATURE IMPORTANCE
# ============================================================

forest = trained_models["Random Forest"]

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

# ============================================================
# 10. REGRESSION COEFFICIENTS
# ============================================================

linear_model = trained_models[
    "Linear Regression"
].named_steps["model"]

coefficients = pd.DataFrame({
    "Feature": X.columns,
    "Standardised_Coefficient": linear_model.coef_
})

coefficients.to_csv(
    OUTPUT / "Linear_Regression_Coefficients.csv",
    index=False
)

# ============================================================
# 11. TRAINING FEATURE CORRELATIONS
# ============================================================

training_data = X_train.copy()
training_data["Disease_Progression"] = y_train

correlation = training_data.corr()

correlation.to_csv(
    OUTPUT / "Training_Feature_Correlation.csv"
)

# ============================================================
# 12. VISUALISATION HELPER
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
# 13. TARGET DISTRIBUTION
# ============================================================

plt.figure()

plt.hist(
    y_train,
    bins=20,
    color="#2563eb",
    edgecolor="white"
)

plt.title("Training Target Distribution")
plt.xlabel("Disease Progression Score")
plt.ylabel("Frequency")

save_chart("01_Target_Distribution.png")

# ============================================================
# 14. TRAIN-TEST DISTRIBUTION
# ============================================================

plt.figure()

bars = plt.bar(
    ["Training", "Testing"],
    [len(X_train), len(X_test)],
    color=["#2563eb", "#0d9488"]
)

plt.bar_label(bars)
plt.title("Training and Testing Dataset Sizes")
plt.ylabel("Number of Observations")

save_chart("02_Train_Test_Split.png")

# ============================================================
# 15. CROSS-VALIDATION COMPARISON
# ============================================================

plt.figure()

plt.barh(
    cv_results["Model"],
    cv_results["CV_RMSE"],
    xerr=cv_results["CV_RMSE_STD"],
    color="#2563eb",
    capsize=4
)

plt.gca().invert_yaxis()
plt.title("Five-Fold Cross-Validation RMSE")
plt.xlabel("Mean RMSE - Lower Is Better")

save_chart("03_Cross_Validation_Comparison.png")

# ============================================================
# 16. TEST RMSE COMPARISON
# ============================================================

plt.figure()

ordered = test_results.sort_values("RMSE")

bars = plt.barh(
    ordered["Model"],
    ordered["RMSE"],
    color="#0d9488"
)

plt.bar_label(bars, fmt="%.2f")
plt.gca().invert_yaxis()
plt.title("Held-Out Test RMSE Comparison")
plt.xlabel("Root Mean Squared Error")

save_chart("04_Test_RMSE_Comparison.png")

# ============================================================
# 17. TEST R-SQUARED COMPARISON
# ============================================================

plt.figure()

ordered = test_results.sort_values(
    "R2",
    ascending=False
)

plt.barh(
    ordered["Model"],
    ordered["R2"],
    color="#7c3aed"
)

plt.axvline(0, color="black", linewidth=1)
plt.gca().invert_yaxis()
plt.title("Held-Out Test R-Squared Comparison")
plt.xlabel("R-Squared - Higher Is Better")

save_chart("05_Test_R2_Comparison.png")

# ============================================================
# 18. ACTUAL VS PREDICTED
# ============================================================

plt.figure()

plt.scatter(
    actual,
    selected_predictions,
    alpha=0.75,
    color="#2563eb"
)

low = min(actual.min(), selected_predictions.min())
high = max(actual.max(), selected_predictions.max())

plt.plot(
    [low, high],
    [low, high],
    linestyle="--",
    color="red",
    label="Perfect Prediction"
)

plt.title(
    "Actual vs Predicted - " + selected_name
)

plt.xlabel("Actual Progression Score")
plt.ylabel("Predicted Progression Score")
plt.legend()

save_chart("06_Actual_vs_Predicted.png")

# ============================================================
# 19. RESIDUAL SCATTER PLOT
# ============================================================

plt.figure()

plt.scatter(
    selected_predictions,
    residuals,
    alpha=0.75,
    color="#0d9488"
)

plt.axhline(
    0,
    linestyle="--",
    color="red"
)

plt.title("Residual Analysis")
plt.xlabel("Predicted Progression Score")
plt.ylabel("Actual Minus Predicted")

save_chart("07_Residual_Analysis.png")

# ============================================================
# 20. RESIDUAL DISTRIBUTION
# ============================================================

plt.figure()

plt.hist(
    residuals,
    bins=15,
    color="#7c3aed",
    edgecolor="white"
)

plt.axvline(
    0,
    color="red",
    linestyle="--"
)

plt.title("Distribution of Prediction Residuals")
plt.xlabel("Residual")
plt.ylabel("Frequency")

save_chart("08_Residual_Distribution.png")

# ============================================================
# 21. FEATURE IMPORTANCE CHART
# ============================================================

plt.figure()

ordered = importance.sort_values(
    "Importance"
)

plt.barh(
    ordered["Feature"],
    ordered["Importance"],
    color="#2563eb"
)

plt.title("Random Forest Feature Importance")
plt.xlabel("Impurity-Based Importance")

save_chart("09_Feature_Importance.png")

# ============================================================
# 22. CORRELATION HEATMAP
# ============================================================

plt.figure(figsize=(12, 9))

plt.imshow(
    correlation,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=45,
    ha="right"
)

plt.yticks(
    range(len(correlation.index)),
    correlation.index
)

for i in range(len(correlation.index)):
    for j in range(len(correlation.columns)):

        plt.text(
            j,
            i,
            f"{correlation.iloc[i, j]:.2f}",
            ha="center",
            va="center",
            fontsize=8
        )

plt.title("Training Dataset Correlation Matrix")

save_chart("10_Feature_Correlation.png")

# ============================================================
# 23. REGRESSION COEFFICIENT CHART
# ============================================================

plt.figure()

ordered = coefficients.sort_values(
    "Standardised_Coefficient"
)

plt.barh(
    ordered["Feature"],
    ordered["Standardised_Coefficient"],
    color="#0d9488"
)

plt.axvline(0, color="black")
plt.title("Linear Regression Feature Coefficients")
plt.xlabel("Coefficient per Standardised Feature Unit")

save_chart("11_Regression_Coefficients.png")

# ============================================================
# 24. BASELINE IMPROVEMENT CHART
# ============================================================

plt.figure()

bars = plt.bar(
    ["Dummy Baseline", selected_name],
    [baseline_rmse, rmse],
    color=["#64748b", "#2563eb"]
)

plt.bar_label(bars, fmt="%.2f")
plt.title("Selected Model vs Baseline")
plt.ylabel("Test RMSE")

save_chart("12_Baseline_Comparison.png")

# ============================================================
# 25. INDEPENDENT NUMERICAL VALIDATION
# ============================================================

manual_mae = np.mean(
    np.abs(actual - selected_predictions)
)

manual_mse = np.mean(
    (actual - selected_predictions) ** 2
)

manual_rmse = np.sqrt(manual_mse)

ss_res = np.sum(
    (actual - selected_predictions) ** 2
)

ss_tot = np.sum(
    (actual - actual.mean()) ** 2
)

manual_r2 = 1 - ss_res / ss_tot

checks = [
    ("Dataset record count", len(data) == 442),

    ("Predictor feature count", X.shape[1] == 10),

    ("Missing values", data.isna().sum().sum() == 0),

    ("Finite dataset values",
     np.isfinite(data.to_numpy()).all()),

    ("Train-test reconciliation",
     len(X_train) + len(X_test) == len(X)),

    ("No train-test row overlap",
     len(set(X_train.index)
         & set(X_test.index)) == 0),

    ("Prediction count",
     len(selected_predictions) == len(y_test)),

    ("Finite predictions",
     np.isfinite(selected_predictions).all()),

    ("Independent MAE",
     np.isclose(mae, manual_mae)),

    ("Independent MSE",
     np.isclose(mse, manual_mse)),

    ("Independent RMSE",
     np.isclose(rmse, manual_rmse)),

    ("Independent R-squared",
     np.isclose(r2, manual_r2)),

    ("Residual reconciliation",
     np.allclose(
         actual,
         selected_predictions + residuals
     )),

    ("Feature importance total",
     np.isclose(
         importance["Importance"].sum(),
         1.0
     )),

    ("Prediction report count",
     len(prediction_report) == len(y_test)),

    ("Cross-validation model selection",
     selected_name ==
     cv_results.loc[
         cv_results["CV_RMSE"].idxmin(),
         "Model"
     ]),

    ("All models evaluated",
     len(test_results) == len(models)),

    ("Non-negative error metrics",
     (test_results[
         ["MAE", "MSE", "RMSE"]
     ] >= 0).all().all())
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
    (validation["Status"] == "PASS").sum()
)

print("\nNUMERICAL VALIDATION")
print(validation.to_string(index=False))

assert all(
    passed for name, passed in checks
), "One or more validation tests failed."

# ============================================================
# 26. MODEL PERSISTENCE
# ============================================================

model_path = (
    OUTPUT / "Selected_Regression_Model.joblib"
)

joblib.dump(
    selected_model,
    model_path
)

reloaded_model = joblib.load(model_path)

reloaded_predictions = reloaded_model.predict(
    X_test
)

assert np.allclose(
    selected_predictions,
    reloaded_predictions
), "Saved model verification failed."

print("\nSAVED MODEL VERIFICATION PASSED")

# ============================================================
# 27. DATASET DOCUMENTATION
# ============================================================

source_text = (
    "Dataset: Scikit-learn Diabetes Dataset\n"
    "Source: Built-in load_diabetes function\n"
    "Records: 442\n"
    "Predictor features: 10\n"
    "Target: Quantitative measure of disease "
    "progression one year after baseline\n"
    "Features loaded without global scaling.\n"
    "Scaling fitted inside training pipelines.\n"
    "Educational use only.\n\n"
    "Reference:\n"
    "https://scikit-learn.org/stable/modules/"
    "generated/sklearn.datasets.load_diabetes.html"
    "\n\n"
    + dataset.DESCR
)

(OUTPUT / "Dataset_Source.txt").write_text(
    source_text,
    encoding="utf-8"
)

# ============================================================
# 28. EXECUTION PERFORMANCE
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
# 29. FINAL PERFORMANCE REPORT
# ============================================================

report_lines = [
    "DIABETES PROGRESSION PREDICTION",
    "SUPERVISED LEARNING - REGRESSION",
    "=" * 55,
    "",
    f"Total records: {len(data)}",
    f"Predictor features: {X.shape[1]}",
    f"Training records: {len(X_train)}",
    f"Testing records: {len(X_test)}",
    "",
    f"Selected model: {selected_name}",
    "Selection method: Lowest training CV RMSE",
    "",
    f"MAE: {mae:.4f}",
    f"MSE: {mse:.4f}",
    f"RMSE: {rmse:.4f}",
    f"R-squared: {r2:.4f}",
    f"Baseline RMSE: {baseline_rmse:.4f}",
    f"RMSE reduction: {improvement:.2f}%",
    "",
    f"Numerical validation: "
    f"{passed_count}/{len(checks)} passed",
    "Saved model verification: PASSED",
    f"Execution time: {elapsed:.2f} seconds",
    f"Scikit-learn version: {sklearn.__version__}",
    "",
    "LIMITATIONS",
    "Small historical benchmark dataset.",
    "No independent external clinical validation.",
    "Feature importance does not establish causation.",
    "R-squared is not classification accuracy.",
    "Predictions are not validated clinical estimates.",
    "Educational use only.",
    "Not suitable for medical decision-making."
]

report = "\n".join(report_lines)

(OUTPUT / "Model_Performance_Report.txt").write_text(
    report,
    encoding="utf-8"
)

# ============================================================
# 30. FINAL CONSOLE RESULTS
# ============================================================

print("\n" + "=" * 65)
print("FINAL MACHINE LEARNING RESULTS")
print("=" * 65)

print(report)

print("\nMODEL TEST COMPARISON")
print(
    test_results.round(4).to_string(index=False)
)

print("\nALL NUMERICAL VALIDATION TESTS PASSED")

print("\nOutput folder:")
print(OUTPUT)

print(
    "\nFiles currently in output folder:",
    sum(p.is_file() for p in OUTPUT.iterdir())
)

print(
    "\nMACHINE LEARNING PROJECT "
    "COMPLETED SUCCESSFULLY"
)
