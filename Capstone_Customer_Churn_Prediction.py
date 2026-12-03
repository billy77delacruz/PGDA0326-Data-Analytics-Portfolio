
# ============================================================
# CAPSTONE PROJECT - PGDA0326
# End-to-End Telecommunications Customer Churn Prediction
# and Retention Intelligence System
# December 2026
# ============================================================

from pathlib import Path
import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    roc_curve
)

# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

SOURCE = (
    "https://raw.githubusercontent.com/"
    "IBM/telco-customer-churn-on-icp4d/"
    "master/data/Telco-Customer-Churn.csv"
)

OUTPUT = Path(__file__).resolve().parent / "Capstone_Churn_Results"
OUTPUT.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("CAPSTONE PROJECT")
print("CUSTOMER CHURN PREDICTION AND RETENTION INTELLIGENCE")
print("=" * 65)

# ============================================================
# 2. DATA ACQUISITION AND CLEANING
# ============================================================

local_file = OUTPUT / "Telco-Customer-Churn.csv"

if local_file.exists():
    df = pd.read_csv(local_file)
else:
    df = pd.read_csv(SOURCE)
    df.to_csv(local_file, index=False)

df.columns = df.columns.str.strip()

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

missing_charges = df["TotalCharges"].isna().sum()

assert df["customerID"].is_unique
assert df["Churn"].isin(["Yes", "No"]).all()

df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0})

total_customers = len(df)
churned = int(df["ChurnFlag"].sum())
retained = total_customers - churned
churn_rate = churned / total_customers * 100

monthly_charges = df.loc[
    df["ChurnFlag"] == 1, "MonthlyCharges"
].sum()

print("\nDATA QUALITY AND BUSINESS KPIs")
print("-" * 65)
print(f"Total customers: {total_customers:,}")
print(f"Churned customers: {churned:,}")
print(f"Retained customers: {retained:,}")
print(f"Churn rate: {churn_rate:.2f}%")
print(f"Missing TotalCharges: {missing_charges}")
print(f"Churned monthly charges: ${monthly_charges:,.2f}")

# ============================================================
# 3. SQL DATABASE AND BUSINESS ANALYSIS
# ============================================================

database = OUTPUT / "Capstone_Customer_Churn.db"

queries = {
    "Contract_Analysis": """
        SELECT Contract,
               COUNT(*) AS Customers,
               SUM(ChurnFlag) AS Churned,
               ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY Contract
        ORDER BY ChurnRate DESC
    """,
    "Internet_Analysis": """
        SELECT InternetService,
               COUNT(*) AS Customers,
               SUM(ChurnFlag) AS Churned,
               ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY InternetService
        ORDER BY ChurnRate DESC
    """,
    "Payment_Analysis": """
        SELECT PaymentMethod,
               COUNT(*) AS Customers,
               SUM(ChurnFlag) AS Churned,
               ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY PaymentMethod
        ORDER BY ChurnRate DESC
    """,
    "Tenure_Analysis": """
        SELECT
            CASE
                WHEN tenure <= 12 THEN '0-12 months'
                WHEN tenure <= 24 THEN '13-24 months'
                WHEN tenure <= 48 THEN '25-48 months'
                ELSE '49+ months'
            END AS TenureGroup,
            COUNT(*) AS Customers,
            SUM(ChurnFlag) AS Churned,
            ROUND(AVG(ChurnFlag) * 100, 2) AS ChurnRate
        FROM customers
        GROUP BY TenureGroup
        ORDER BY ChurnRate DESC
    """
}

sql_results = {}

with sqlite3.connect(database) as conn:
    df.to_sql(
        "customers", conn,
        if_exists="replace", index=False
    )

    for name, query in queries.items():
        sql_results[name] = pd.read_sql_query(query, conn)

        sql_results[name].to_csv(
            OUTPUT / f"{name}.csv", index=False
        )

        print(f"\n{name}")
        print(sql_results[name].to_string(index=False))

with open(
    OUTPUT / "Capstone_SQL_Queries.sql",
    "w", encoding="utf-8"
) as file:
    for name, query in queries.items():
        file.write(f"-- {name}\n{query.strip()};\n\n")

# ============================================================
# 4. MACHINE LEARNING DATA PREPARATION
# ============================================================

X = df.drop(
    columns=["customerID", "Churn", "ChurnFlag"]
)

y = df["ChurnFlag"]

numeric_features = X.select_dtypes(
    include=np.number
).columns.tolist()

categorical_features = [
    column for column in X.columns
    if column not in numeric_features
]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

# ============================================================
# 5. TRAIN PREDICTIVE MODEL
# ============================================================

model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=2000,
        random_state=42
    ))
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)

baseline_predictions = baseline.predict(X_test)

# ============================================================
# 6. MODEL EVALUATION
# ============================================================

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(
    y_test, predictions, zero_division=0
)
recall = recall_score(
    y_test, predictions, zero_division=0
)
f1 = f1_score(
    y_test, predictions, zero_division=0
)
auc = roc_auc_score(y_test, probabilities)

baseline_accuracy = accuracy_score(
    y_test, baseline_predictions
)

cm = confusion_matrix(y_test, predictions, labels=[0, 1])
tn, fp, fn, tp = cm.ravel()

print("\nMACHINE LEARNING MODEL EVALUATION")
print("-" * 65)
print(f"Training records: {len(X_train):,}")
print(f"Testing records: {len(X_test):,}")
print(f"Baseline accuracy: {baseline_accuracy:.4f}")
print(f"Model accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1 score: {f1:.4f}")
print(f"ROC-AUC: {auc:.4f}")

print("\nCONFUSION MATRIX")
print(cm)

print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test, predictions,
    target_names=["Retained", "Churned"],
    zero_division=0
))

metrics = pd.DataFrame({
    "Metric": [
        "Baseline Accuracy",
        "Model Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "ROC-AUC",
        "Training Records",
        "Testing Records"
    ],
    "Value": [
        baseline_accuracy,
        accuracy,
        precision,
        recall,
        f1,
        auc,
        len(X_train),
        len(X_test)
    ]
})

metrics.to_csv(
    OUTPUT / "Model_Performance.csv", index=False
)

# ============================================================
# 7. CUSTOMER RISK CLASSIFICATION
# Held-out test records only
# ============================================================

risk = df.loc[
    X_test.index,
    ["customerID", "Contract", "InternetService",
     "PaymentMethod", "tenure", "MonthlyCharges", "Churn"]
].copy()

risk["ChurnProbability"] = probabilities
risk["PredictedChurn"] = predictions

risk["RiskCategory"] = pd.cut(
    risk["ChurnProbability"],
    bins=[-0.001, 0.30, 0.60, 1.0],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)

recommendations = {
    "Low": "Maintain customer engagement",
    "Medium": "Proactive satisfaction review",
    "High": "Priority retention intervention"
}

risk["RecommendedAction"] = (
    risk["RiskCategory"].map(recommendations)
)

risk = risk.sort_values(
    "ChurnProbability", ascending=False
)

risk.to_csv(
    OUTPUT / "Customer_Risk_Predictions.csv", index=False
)

risk_summary = (
    risk.groupby("RiskCategory", observed=False)
    .agg(
        Customers=("customerID", "count"),
        AverageRisk=("ChurnProbability", "mean"),
        MonthlyCharges=("MonthlyCharges", "sum")
    )
    .reset_index()
)

print("\nCUSTOMER RISK SEGMENTATION")
print("-" * 65)
print(risk_summary.to_string(index=False))

with sqlite3.connect(database) as conn:
    risk.to_sql(
        "customer_risk_predictions",
        conn,
        if_exists="replace",
        index=False
    )

    priority_customers = pd.read_sql_query("""
        SELECT customerID, Contract, MonthlyCharges,
               ChurnProbability, RiskCategory
        FROM customer_risk_predictions
        WHERE RiskCategory = 'High'
          AND Churn = 'No'
        ORDER BY ChurnProbability DESC
    """, conn)

priority_customers.to_csv(
    OUTPUT / "Priority_Retention_Customers.csv",
    index=False
)

# ============================================================
# 8. BUSINESS IMPACT SCENARIOS
# ============================================================

scenarios = pd.DataFrame({
    "RetentionScenario": [0.05, 0.10, 0.15]
})

scenarios["EstimatedCustomersRetained"] = (
    scenarios["RetentionScenario"] * churned
).round().astype(int)

scenarios["PotentialMonthlyRevenue"] = (
    scenarios["RetentionScenario"] * monthly_charges
).round(2)

scenarios["PotentialAnnualRevenue"] = (
    scenarios["RetentionScenario"] * monthly_charges * 12
).round(2)

print("\nHYPOTHETICAL BUSINESS IMPACT")
print(scenarios.to_string(index=False))

# ============================================================
# 9. NUMERICAL VALIDATION
# ============================================================

checks = {
    "Expected customer count": total_customers == 7043,
    "Expected churn count": churned == 1869,
    "Expected retained count": retained == 5174,
    "Customer reconciliation":
        churned + retained == total_customers,
    "Expected churn rate":
        round(churn_rate, 2) == 26.54,
    "Monthly charge reconciliation":
        np.isclose(monthly_charges, 139130.85),
    "Unique customer IDs":
        df["customerID"].is_unique,
    "Contract reconciliation":
        sql_results["Contract_Analysis"]["Churned"].sum()
        == churned,
    "Internet reconciliation":
        sql_results["Internet_Analysis"]["Churned"].sum()
        == churned,
    "Payment reconciliation":
        sql_results["Payment_Analysis"]["Churned"].sum()
        == churned,
    "Tenure reconciliation":
        sql_results["Tenure_Analysis"]["Churned"].sum()
        == churned,
    "Train-test reconciliation":
        len(X_train) + len(X_test) == total_customers,
    "No train-test overlap":
        len(set(X_train.index) & set(X_test.index)) == 0,
    "Confusion matrix reconciliation":
        tn + fp + fn + tp == len(X_test),
    "Probability range":
        bool(np.all((probabilities >= 0) &
                    (probabilities <= 1))),
    "Risk classification reconciliation":
        risk_summary["Customers"].sum() == len(X_test),
    "Prediction count":
        len(predictions) == len(X_test),
    "Target excluded from model":
        "Churn" not in X.columns
        and "ChurnFlag" not in X.columns
}

validation = pd.DataFrame({
    "ValidationCheck": list(checks.keys()),
    "Result": [
        "PASS" if result else "FAIL"
        for result in checks.values()
    ]
})

passed = sum(bool(result) for result in checks.values())

print("\nNUMERICAL VALIDATION")
print("-" * 65)
print(validation.to_string(index=False))
print(f"\nVALIDATION: {passed}/{len(checks)} PASSED")

validation.to_csv(
    OUTPUT / "Numerical_Validation.csv", index=False
)

# ============================================================
# 10. VISUALISATION
# ============================================================

plt.figure(figsize=(8, 5))
plt.bar(
    ["Retained", "Churned"],
    [retained, churned],
    color=["steelblue", "indianred"]
)
plt.title("Historical Customer Churn")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig(
    OUTPUT / "Customer_Churn.png", dpi=150
)
plt.close()

plt.figure(figsize=(9, 5))
contract = sql_results["Contract_Analysis"]

plt.bar(
    contract["Contract"],
    contract["ChurnRate"],
    color="steelblue"
)
plt.title("Churn Rate by Contract Type")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.savefig(
    OUTPUT / "Contract_Churn.png", dpi=150
)
plt.close()

plt.figure(figsize=(7, 5))
plt.imshow(cm, cmap="Blues")
plt.colorbar()

for i in range(2):
    for j in range(2):
        plt.text(j, i, cm[i, j],
                 ha="center", va="center")

plt.xticks([0, 1], ["Retained", "Churned"])
plt.yticks([0, 1], ["Retained", "Churned"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Model Confusion Matrix")
plt.tight_layout()
plt.savefig(
    OUTPUT / "Confusion_Matrix.png", dpi=150
)
plt.close()

fpr, tpr, thresholds = roc_curve(
    y_test, probabilities
)

plt.figure(figsize=(7, 5))
plt.plot(fpr, tpr, label=f"ROC-AUC = {auc:.3f}")
plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()
plt.tight_layout()
plt.savefig(
    OUTPUT / "ROC_Curve.png", dpi=150
)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(
    risk_summary["RiskCategory"].astype(str),
    risk_summary["Customers"],
    color=["seagreen", "orange", "indianred"]
)
plt.title("Held-Out Customer Risk Classification")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig(
    OUTPUT / "Customer_Risk_Levels.png", dpi=150
)
plt.close()

# ============================================================
# 11. EXCEL REPORTING
# ============================================================

kpis = pd.DataFrame({
    "Indicator": [
        "Total Customers",
        "Churned Customers",
        "Retained Customers",
        "Churn Rate (%)",
        "Average Monthly Charge",
        "Churned Monthly Charges",
        "Missing TotalCharges"
    ],
    "Value": [
        total_customers,
        churned,
        retained,
        churn_rate,
        df["MonthlyCharges"].mean(),
        monthly_charges,
        missing_charges
    ]
})

kpis.to_csv(OUTPUT / "Business_KPIs.csv", index=False)
scenarios.to_csv(OUTPUT / "Business_Scenarios.csv", index=False)
risk_summary.to_csv(OUTPUT / "Risk_Summary.csv", index=False)

try:
    with pd.ExcelWriter(
        OUTPUT / "Capstone_Analytics_Report.xlsx",
        engine="openpyxl"
    ) as writer:

        kpis.to_excel(
            writer, sheet_name="Business KPIs", index=False
        )

        metrics.to_excel(
            writer, sheet_name="Model Performance", index=False
        )

        risk.to_excel(
            writer, sheet_name="Risk Predictions", index=False
        )

        risk_summary.to_excel(
            writer, sheet_name="Risk Summary", index=False
        )

        priority_customers.to_excel(
            writer, sheet_name="Priority Customers", index=False
        )

        scenarios.to_excel(
            writer, sheet_name="Business Scenarios", index=False
        )

        validation.to_excel(
            writer, sheet_name="Validation", index=False
        )

        for name, result in sql_results.items():
            result.to_excel(
                writer, sheet_name=name, index=False
            )

    print("\nExcel report exported successfully.")

except ImportError:
    print("\nExcel export requires openpyxl.")
    print("CSV results remain available.")

# ============================================================
# 12. INTEGRATION AND PROJECT SUMMARY
# ============================================================

dashboard_url = (
    "https://pgda0326-data-analytics-portfolio-"
    "aubjthc5z2chekljmbnw6m.streamlit.app/"
)

summary = f"""
CAPSTONE PROJECT SUMMARY

Dataset: IBM Telco Customer Churn
Total customers: {total_customers}
Historical churn rate: {churn_rate:.2f}%

MODEL PERFORMANCE
Baseline accuracy: {baseline_accuracy:.4f}
Accuracy: {accuracy:.4f}
Precision: {precision:.4f}
Recall: {recall:.4f}
F1 score: {f1:.4f}
ROC-AUC: {auc:.4f}

Numerical validation: {passed}/{len(checks)} passed

EXISTING SUPPORTING DASHBOARD
{dashboard_url}

REUSED COMPONENTS
IBM Telco dataset and existing descriptive dashboard.

NEW COMPONENTS
SQLite database, SQL queries, predictive model,
held-out evaluation, customer risk segmentation,
retention prioritisation and integrated Excel reporting.

LIMITATIONS
Historical test-set scores are not live predictions.
Risk thresholds are illustrative and require business testing.
Model performance does not establish causal relationships.
Financial scenarios are hypothetical, not guaranteed savings.
The existing Streamlit dashboard remains descriptive.

AI DISCLOSURE
AI assistance supported code development and documentation.
Actual execution results must be reviewed before submission.
"""

(OUTPUT / "Capstone_Project_Summary.txt").write_text(
    summary, encoding="utf-8"
)

print("\n" + "=" * 65)
print("CAPSTONE EXECUTION FINISHED")
print(f"VALIDATION: {passed}/{len(checks)} PASSED")
print(f"Results saved in: {OUTPUT}")

if passed == len(checks):
    print("All numerical reconciliation checks passed.")
else:
    print("Review failed checks before submission.")

print("=" * 65)
