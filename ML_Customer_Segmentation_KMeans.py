
# ============================================================
# MACHINE LEARNING PROJECT 3
# CUSTOMER SEGMENTATION USING K-MEANS CLUSTERING
# Category: Unsupervised Learning
# Dataset: Simulated Retail Customer Data
# ============================================================

import time
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import sklearn

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    silhouette_score,
    silhouette_samples,
    davies_bouldin_score,
    calinski_harabasz_score
)

from threadpoolctl import threadpool_limits

START = time.perf_counter()
SEED = 42

OUTPUT = (
    Path.home()
    / "Documents"
    / "ML_Customer_Segmentation_Results"
)

OUTPUT.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(SEED)

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12
})

print("=" * 65)
print("CUSTOMER SEGMENTATION USING K-MEANS")
print("UNSUPERVISED MACHINE LEARNING")
print("=" * 65)

# ============================================================
# 1. SIMULATED CUSTOMER DATA GENERATION
# ============================================================

# Each specification defines a fictional customer population.
# These are simulation assumptions, not observed market data.
# No predefined group labels are supplied to the model.

specifications = [
    (250, 26000, 8, 35, 25, 15),
    (250, 48000, 22, 65, 12, 30),
    (250, 85000, 42, 120, 5, 45),
    (250, 65000, 5, 80, 100, 35)
]

frames = []

for n, income, frequency, basket, recency, tenure in specifications:

    frame = pd.DataFrame({
        "Annual_Income_GBP": np.clip(
            rng.normal(income, 6500, n),
            12000, 150000
        ).round(2),

        "Annual_Purchase_Frequency": np.clip(
            rng.normal(frequency, 4, n),
            1, 100
        ).round().astype(int),

        "Average_Basket_Value_GBP": np.clip(
            rng.normal(basket, 12, n),
            5, 250
        ).round(2),

        "Recency_Days": np.clip(
            rng.normal(recency, 8, n),
            1, 365
        ).round().astype(int),

        "Customer_Tenure_Months": np.clip(
            rng.normal(tenure, 6, n),
            1, 120
        ).round().astype(int)
    })

    frames.append(frame)

customers = pd.concat(
    frames,
    ignore_index=True
)

customers = customers.sample(
    frac=1,
    random_state=SEED
).reset_index(drop=True)

customers.insert(
    0,
    "Customer_ID",
    [f"CUST{i:04d}" for i in range(1, 1001)]
)

customers["Estimated_Annual_Spend_GBP"] = (
    customers["Annual_Purchase_Frequency"]
    * customers["Average_Basket_Value_GBP"]
).round(2)

customers.to_csv(
    OUTPUT / "Simulated_Customer_Data.csv",
    index=False
)

# ============================================================
# 2. FEATURE SELECTION
# ============================================================

FEATURES = [
    "Annual_Income_GBP",
    "Annual_Purchase_Frequency",
    "Average_Basket_Value_GBP",
    "Recency_Days",
    "Customer_Tenure_Months"
]

# Customer identifiers and derived annual spending
# are excluded from the clustering features.
# This avoids directly duplicating spending information.

X = customers[FEATURES].copy()

print("\nDATASET INFORMATION")
print("Dataset type: Simulated")
print("Total customers:", len(customers))
print("Clustering features:", len(FEATURES))
print("Missing values:", customers.isna().sum().sum())

# ============================================================
# 3. DATA QUALITY ASSESSMENT
# ============================================================

quality = pd.DataFrame({
    "Column": customers.columns,
    "Data_Type": customers.dtypes.astype(str).values,
    "Missing_Values": customers.isna().sum().values,
    "Unique_Values": customers.nunique().values
})

quality.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

customers.describe(
    include="number"
).T.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

assert len(customers) == 1000
assert customers["Customer_ID"].is_unique
assert customers.isna().sum().sum() == 0
assert np.isfinite(X.to_numpy()).all()

# ============================================================
# 4. FEATURE STANDARDISATION
# ============================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

scaling_report = pd.DataFrame({
    "Feature": FEATURES,
    "Original_Mean": X.mean().values,
    "Original_Std": X.std(ddof=0).values,
    "Scaled_Mean": X_scaled.mean(axis=0),
    "Scaled_Std": X_scaled.std(axis=0)
})

scaling_report.to_csv(
    OUTPUT / "Feature_Scaling_Report.csv",
    index=False
)

# ============================================================
# 5. CLUSTER SIZE EVALUATION
# ============================================================

evaluation_rows = []

print("\nEVALUATING CLUSTER SIZES")

# Limit numerical library threads to reduce memory
# pressure and excessive CPU usage on Windows.

with threadpool_limits(limits=1):

    for k in range(2, 11):

        candidate = KMeans(
            n_clusters=k,
            n_init=20,
            random_state=SEED
        )

        labels = candidate.fit_predict(X_scaled)

        evaluation_rows.append({
            "Clusters": k,
            "Inertia": candidate.inertia_,
            "Silhouette_Score": silhouette_score(
                X_scaled, labels
            ),
            "Davies_Bouldin_Index": davies_bouldin_score(
                X_scaled, labels
            ),
            "Calinski_Harabasz_Score": calinski_harabasz_score(
                X_scaled, labels
            )
        })

        print("Completed evaluation for K =", k)

evaluation = pd.DataFrame(evaluation_rows)

evaluation.to_csv(
    OUTPUT / "Cluster_Evaluation_Results.csv",
    index=False
)

best_row = evaluation.loc[
    evaluation["Silhouette_Score"].idxmax()
]

best_k = int(best_row["Clusters"])

print("\nCLUSTER EVALUATION RESULTS")
print(evaluation.round(4).to_string(index=False))
print("\nSelected number of clusters:", best_k)

# ============================================================
# 6. FINAL K-MEANS MODEL
# ============================================================

model = Pipeline([
    ("scaler", StandardScaler()),
    ("kmeans", KMeans(
        n_clusters=best_k,
        n_init=20,
        random_state=SEED
    ))
])

with threadpool_limits(limits=1):
    model.fit(X)
    final_labels = model.predict(X)

customers["Cluster"] = final_labels

final_scaled = model.named_steps[
    "scaler"
].transform(X)

kmeans = model.named_steps["kmeans"]

silhouette = silhouette_score(
    final_scaled,
    final_labels
)

db_index = davies_bouldin_score(
    final_scaled,
    final_labels
)

ch_score = calinski_harabasz_score(
    final_scaled,
    final_labels
)

# ============================================================
# 7. CUSTOMER SEGMENT PROFILES
# ============================================================

profiles = customers.groupby(
    "Cluster"
).agg(
    Customers=("Customer_ID", "count"),
    Average_Income_GBP=("Annual_Income_GBP", "mean"),
    Average_Purchase_Frequency=(
        "Annual_Purchase_Frequency", "mean"
    ),
    Average_Basket_GBP=(
        "Average_Basket_Value_GBP", "mean"
    ),
    Average_Recency_Days=("Recency_Days", "mean"),
    Average_Tenure_Months=(
        "Customer_Tenure_Months", "mean"
    ),
    Average_Annual_Spend_GBP=(
        "Estimated_Annual_Spend_GBP", "mean"
    ),
    Total_Annual_Spend_GBP=(
        "Estimated_Annual_Spend_GBP", "sum"
    )
).reset_index()

profiles["Customer_Share_Percent"] = (
    profiles["Customers"] / len(customers) * 100
)

total_spend = customers[
    "Estimated_Annual_Spend_GBP"
].sum()

profiles["Spend_Share_Percent"] = (
    profiles["Total_Annual_Spend_GBP"]
    / total_spend * 100
)

# ============================================================
# 8. DESCRIPTIVE SEGMENT NAMES
# ============================================================

# Segment names are assigned after clustering.
# They are descriptive interpretations, not known labels.

spend_order = profiles.sort_values(
    "Average_Annual_Spend_GBP",
    ascending=False
)["Cluster"].tolist()

name_map = {
    cluster: f"Spend Rank {rank}"
    for rank, cluster in enumerate(
        spend_order, start=1
    )
}

name_map[spend_order[0]] = "Highest-Spend Segment"
name_map[spend_order[-1]] = "Lowest-Spend Segment"

profiles["Segment_Name"] = profiles[
    "Cluster"
].map(name_map)

customers["Segment_Name"] = customers[
    "Cluster"
].map(name_map)

profiles.round(4).to_csv(
    OUTPUT / "Customer_Segment_Profiles.csv",
    index=False
)

customers.to_csv(
    OUTPUT / "Customer_Cluster_Assignments.csv",
    index=False
)

# ============================================================
# 9. CLUSTER CENTROIDS
# ============================================================

centres_scaled = kmeans.cluster_centers_

centres_original = model.named_steps[
    "scaler"
].inverse_transform(centres_scaled)

centroid_report = pd.DataFrame(
    centres_original,
    columns=FEATURES
)

centroid_report.insert(
    0,
    "Cluster",
    range(best_k)
)

centroid_report.to_csv(
    OUTPUT / "Cluster_Centroids.csv",
    index=False
)

# ============================================================
# 10. PRINCIPAL COMPONENT ANALYSIS
# ============================================================

pca = PCA(n_components=2)

coordinates = pca.fit_transform(
    final_scaled
)

pca_report = pd.DataFrame({
    "Customer_ID": customers["Customer_ID"],
    "PC1": coordinates[:, 0],
    "PC2": coordinates[:, 1],
    "Cluster": final_labels
})

pca_report.to_csv(
    OUTPUT / "PCA_Customer_Coordinates.csv",
    index=False
)

pca_variance = pd.DataFrame({
    "Component": ["PC1", "PC2"],
    "Explained_Variance_Ratio":
        pca.explained_variance_ratio_
})

pca_variance.to_csv(
    OUTPUT / "PCA_Explained_Variance.csv",
    index=False
)

# ============================================================
# 11. INDIVIDUAL SILHOUETTE SCORES
# ============================================================

individual_scores = silhouette_samples(
    final_scaled,
    final_labels
)

silhouette_report = pd.DataFrame({
    "Customer_ID": customers["Customer_ID"],
    "Cluster": final_labels,
    "Silhouette_Score": individual_scores
})

silhouette_report.to_csv(
    OUTPUT / "Customer_Silhouette_Scores.csv",
    index=False
)

# ============================================================
# 12. FINAL CLUSTERING METRICS
# ============================================================

metrics = pd.DataFrame({
    "Metric": [
        "Selected_Clusters",
        "Silhouette_Score",
        "Davies_Bouldin_Index",
        "Calinski_Harabasz_Score",
        "Inertia",
        "PCA_Explained_Variance",
        "Total_Estimated_Annual_Spend_GBP"
    ],
    "Value": [
        best_k,
        silhouette,
        db_index,
        ch_score,
        kmeans.inertia_,
        pca.explained_variance_ratio_.sum(),
        total_spend
    ]
})

metrics.to_csv(
    OUTPUT / "Final_Clustering_Metrics.csv",
    index=False
)

# ============================================================
# 13. ILLUSTRATIVE BUSINESS RECOMMENDATIONS
# ============================================================

recommendations = []

for _, row in profiles.iterrows():

    if row["Cluster"] == spend_order[0]:

        action = (
            "Consider testing loyalty rewards "
            "and premium product recommendations."
        )

    elif row["Average_Recency_Days"] > customers[
        "Recency_Days"
    ].median():

        action = (
            "Consider testing customer "
            "reactivation campaigns."
        )

    else:

        action = (
            "Consider testing relevant offers "
            "and repeat-purchase incentives."
        )

    recommendations.append({
        "Cluster": row["Cluster"],
        "Segment_Name": row["Segment_Name"],
        "Proposed_Action": action,
        "Status": "Illustrative - not experimentally validated"
    })

pd.DataFrame(recommendations).to_csv(
    OUTPUT / "Segment_Business_Recommendations.csv",
    index=False
)

# ============================================================
# 14. FEATURE CORRELATION
# ============================================================

correlation = X.corr()

correlation.to_csv(
    OUTPUT / "Feature_Correlation.csv"
)

# ============================================================
# 15. CHART SAVING HELPER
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
# 16. ELBOW METHOD
# ============================================================

plt.figure()

plt.plot(
    evaluation["Clusters"],
    evaluation["Inertia"],
    marker="o",
    color="#2563eb"
)

plt.axvline(
    best_k,
    color="red",
    linestyle="--",
    label="Selected K"
)

plt.title("Elbow Method - Cluster Inertia")
plt.xlabel("Number of Clusters")
plt.ylabel("Within-Cluster Sum of Squares")
plt.legend()

save_chart("01_Elbow_Method.png")

# ============================================================
# 17. SILHOUETTE SCORE COMPARISON
# ============================================================

plt.figure()

plt.plot(
    evaluation["Clusters"],
    evaluation["Silhouette_Score"],
    marker="o",
    color="#0d9488"
)

plt.axvline(
    best_k,
    color="red",
    linestyle="--"
)

plt.title("Silhouette Score by Cluster Size")
plt.xlabel("Number of Clusters")
plt.ylabel("Silhouette Score")

save_chart("02_Silhouette_Comparison.png")

# ============================================================
# 18. DAVIES-BOULDIN COMPARISON
# ============================================================

plt.figure()

plt.plot(
    evaluation["Clusters"],
    evaluation["Davies_Bouldin_Index"],
    marker="o",
    color="#7c3aed"
)

plt.title("Davies-Bouldin Index")
plt.xlabel("Number of Clusters")
plt.ylabel("Index - Lower Is Better")

save_chart("03_Davies_Bouldin_Comparison.png")

# ============================================================
# 19. CALINSKI-HARABASZ COMPARISON
# ============================================================

plt.figure()

plt.plot(
    evaluation["Clusters"],
    evaluation["Calinski_Harabasz_Score"],
    marker="o",
    color="#2563eb"
)

plt.title("Calinski-Harabasz Score")
plt.xlabel("Number of Clusters")
plt.ylabel("Score - Higher Is Better")

save_chart("04_Calinski_Harabasz_Comparison.png")

# ============================================================
# 20. PCA CLUSTER VISUALISATION
# ============================================================

plt.figure()

for cluster in range(best_k):

    mask = final_labels == cluster

    plt.scatter(
        coordinates[mask, 0],
        coordinates[mask, 1],
        alpha=0.65,
        label=f"Cluster {cluster}"
    )

plt.title("Customer Segments - PCA Projection")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()

save_chart("05_PCA_Customer_Clusters.png")

# ============================================================
# 21. CUSTOMER COUNT BY SEGMENT
# ============================================================

plt.figure()

bars = plt.bar(
    profiles["Cluster"].astype(str),
    profiles["Customers"],
    color="#2563eb"
)

plt.bar_label(bars)
plt.title("Customer Count by Cluster")
plt.xlabel("Cluster")
plt.ylabel("Customers")

save_chart("06_Customer_Count_by_Cluster.png")

# ============================================================
# 22. AVERAGE ANNUAL SPENDING
# ============================================================

plt.figure()

bars = plt.bar(
    profiles["Cluster"].astype(str),
    profiles["Average_Annual_Spend_GBP"],
    color="#0d9488"
)

plt.bar_label(bars, fmt="%.0f")
plt.title("Average Estimated Annual Spend")
plt.xlabel("Cluster")
plt.ylabel("GBP")

save_chart("07_Average_Spend_by_Cluster.png")

# ============================================================
# 23. TOTAL ANNUAL SPENDING
# ============================================================

plt.figure()

plt.bar(
    profiles["Cluster"].astype(str),
    profiles["Total_Annual_Spend_GBP"],
    color="#7c3aed"
)

plt.title("Total Estimated Annual Spend by Cluster")
plt.xlabel("Cluster")
plt.ylabel("GBP")

save_chart("08_Total_Spend_by_Cluster.png")

# ============================================================
# 24. PURCHASE FREQUENCY
# ============================================================

plt.figure()

plt.bar(
    profiles["Cluster"].astype(str),
    profiles["Average_Purchase_Frequency"],
    color="#2563eb"
)

plt.title("Average Purchase Frequency by Cluster")
plt.xlabel("Cluster")
plt.ylabel("Annual Purchases")

save_chart("09_Purchase_Frequency_by_Cluster.png")

# ============================================================
# 25. CUSTOMER RECENCY
# ============================================================

plt.figure()

plt.bar(
    profiles["Cluster"].astype(str),
    profiles["Average_Recency_Days"],
    color="#0d9488"
)

plt.title("Average Customer Recency")
plt.xlabel("Cluster")
plt.ylabel("Days Since Last Purchase")

save_chart("10_Recency_by_Cluster.png")

# ============================================================
# 26. INCOME AND ANNUAL SPENDING
# ============================================================

plt.figure()

for cluster in range(best_k):

    subset = customers[
        customers["Cluster"] == cluster
    ]

    plt.scatter(
        subset["Annual_Income_GBP"],
        subset["Estimated_Annual_Spend_GBP"],
        alpha=0.55,
        label=f"Cluster {cluster}"
    )

plt.title("Annual Income vs Estimated Annual Spend")
plt.xlabel("Annual Income - GBP")
plt.ylabel("Estimated Annual Spend - GBP")
plt.legend()

save_chart("11_Income_vs_Spending.png")

# ============================================================
# 27. STANDARDISED CENTROID HEATMAP
# ============================================================

plt.figure(figsize=(12, 6))

plt.imshow(
    centres_scaled,
    cmap="coolwarm",
    aspect="auto"
)

plt.colorbar(label="Standardised Feature Value")

plt.xticks(
    range(len(FEATURES)),
    FEATURES,
    rotation=35,
    ha="right"
)

plt.yticks(
    range(best_k),
    [f"Cluster {i}" for i in range(best_k)]
)

for i in range(best_k):

    for j in range(len(FEATURES)):

        plt.text(
            j,
            i,
            f"{centres_scaled[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.title("Standardised Customer Segment Profiles")

save_chart("12_Cluster_Profile_Heatmap.png")

# ============================================================
# 28. SILHOUETTE DISTRIBUTION
# ============================================================

plt.figure()

plt.hist(
    individual_scores,
    bins=25,
    color="#2563eb",
    edgecolor="white"
)

plt.axvline(
    silhouette,
    color="red",
    linestyle="--",
    label="Mean Silhouette"
)

plt.title("Customer Silhouette Score Distribution")
plt.xlabel("Silhouette Score")
plt.ylabel("Customers")
plt.legend()

save_chart("13_Silhouette_Distribution.png")

# ============================================================
# 29. FEATURE CORRELATION HEATMAP
# ============================================================

plt.figure(figsize=(11, 8))

plt.imshow(
    correlation,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(FEATURES)),
    FEATURES,
    rotation=35,
    ha="right"
)

plt.yticks(
    range(len(FEATURES)),
    FEATURES
)

for i in range(len(FEATURES)):

    for j in range(len(FEATURES)):

        plt.text(
            j,
            i,
            f"{correlation.iloc[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.title("Customer Feature Correlation")

save_chart("14_Feature_Correlation.png")

# ============================================================
# 30. INDEPENDENT NUMERICAL VALIDATION
# ============================================================

manual_inertia = np.sum(
    (
        final_scaled
        - centres_scaled[final_labels]
    ) ** 2
)

checks = [
    ("Customer count", len(customers) == 1000),

    ("Unique customer identifiers",
     customers["Customer_ID"].is_unique),

    ("Missing values",
     customers.isna().sum().sum() == 0),

    ("Five clustering features",
     X.shape[1] == 5),

    ("Finite feature values",
     np.isfinite(X.to_numpy()).all()),

    ("Positive feature values",
     (X > 0).all().all()),

    ("Standardised feature means",
     np.allclose(X_scaled.mean(axis=0), 0)),

    ("Standardised feature variances",
     np.allclose(X_scaled.std(axis=0), 1)),

    ("Nine candidate cluster sizes",
     len(evaluation) == 9),

    ("Selected cluster count",
     len(np.unique(final_labels)) == best_k),

    ("All customers assigned",
     len(final_labels) == len(customers)),

    ("Cluster count reconciliation",
     profiles["Customers"].sum() == len(customers)),

    ("Customer share reconciliation",
     np.isclose(
         profiles["Customer_Share_Percent"].sum(),
         100
     )),

    ("Annual spending reconciliation",
     np.isclose(
         profiles["Total_Annual_Spend_GBP"].sum(),
         total_spend
     )),

    ("Spending share reconciliation",
     np.isclose(
         profiles["Spend_Share_Percent"].sum(),
         100
     )),

    ("Annual spending calculation",
     np.allclose(
         customers["Estimated_Annual_Spend_GBP"],
         customers["Annual_Purchase_Frequency"]
         * customers["Average_Basket_Value_GBP"]
     )),

    ("Silhouette score range",
     -1 <= silhouette <= 1),

    ("Independent silhouette reconciliation",
     np.isclose(
         individual_scores.mean(),
         silhouette
     )),

    ("Independent inertia reconciliation",
     np.isclose(
         manual_inertia,
         kmeans.inertia_
     )),

    ("PCA coordinate dimensions",
     coordinates.shape == (1000, 2)),

    ("PCA explained variance range",
     0 < pca.explained_variance_ratio_.sum() <= 1),

    ("Cluster selection verification",
     best_k == int(
         evaluation.loc[
             evaluation["Silhouette_Score"].idxmax(),
             "Clusters"
         ]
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
    (validation["Status"] == "PASS").sum()
)

print("\nNUMERICAL VALIDATION")
print(validation.to_string(index=False))

assert all(
    passed for name, passed in checks
), "One or more validation tests failed."

# ============================================================
# 31. MODEL PERSISTENCE
# ============================================================

model_path = (
    OUTPUT / "Selected_KMeans_Model.joblib"
)

joblib.dump(model, model_path)

reloaded_model = joblib.load(model_path)

with threadpool_limits(limits=1):

    reloaded_labels = reloaded_model.predict(X)

assert np.array_equal(
    final_labels,
    reloaded_labels
), "Saved model verification failed."

print("\nSAVED MODEL VERIFICATION PASSED")

# ============================================================
# 32. DATASET DOCUMENTATION
# ============================================================

dataset_documentation = """
DATASET SOURCE AND SIMULATION METHODOLOGY

Dataset: Simulated Retail Customer Data
Total customers: 1000
Random seed: 42

All customer records are fictional.
No actual customer information is used.

Four fictional customer populations were generated
using different assumed distributions for income,
purchase frequency, basket value, recency and tenure.

The population identifiers were not included
as features or supplied to the clustering model.

Customer identifiers were excluded from clustering.

Estimated annual spending was calculated as
purchase frequency multiplied by average basket value.

Annual spending was excluded from the clustering
features to avoid duplicating spending information.

The simulation was designed to contain customer
structure. Consequently, strong clustering results
do not demonstrate equivalent performance on
real-world customer data.

Business recommendations are illustrative only.
They have not been validated through experiments.

Academic acceptance of simulated data should
be confirmed before final submission.
"""

(OUTPUT / "Dataset_Source.txt").write_text(
    dataset_documentation.strip(),
    encoding="utf-8"
)

# ============================================================
# 33. EXECUTION PERFORMANCE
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
# 34. FINAL PERFORMANCE REPORT
# ============================================================

report_lines = [
    "CUSTOMER SEGMENTATION USING K-MEANS",
    "UNSUPERVISED MACHINE LEARNING",
    "=" * 55,
    "",
    "Dataset: Simulated retail customers",
    f"Total customers: {len(customers)}",
    f"Clustering features: {len(FEATURES)}",
    "Candidate cluster sizes: 2 to 10",
    f"Selected clusters: {best_k}",
    "Selection method: Highest silhouette score",
    "",
    f"Silhouette score: {silhouette:.4f}",
    f"Davies-Bouldin index: {db_index:.4f}",
    f"Calinski-Harabasz score: {ch_score:.4f}",
    f"Inertia: {kmeans.inertia_:.4f}",
    f"PCA explained variance: "
    f"{pca.explained_variance_ratio_.sum():.2%}",
    "",
    f"Estimated annual spend: GBP {total_spend:,.2f}",
    "",
    f"Numerical validation: "
    f"{passed_count}/{len(checks)} passed",
    "Saved model verification: PASSED",
    f"Execution time: {elapsed:.2f} seconds",
    f"Scikit-learn version: {sklearn.__version__}",
    "",
    "LIMITATIONS",
    "All customer records are simulated.",
    "The simulation contains designed group structure.",
    "Clustering metrics are internal measurements.",
    "No external customer validation was performed.",
    "Segment names are descriptive interpretations.",
    "Business recommendations are illustrative.",
    "Educational use only."
]

report = "\n".join(report_lines)

(OUTPUT / "Model_Performance_Report.txt").write_text(
    report,
    encoding="utf-8"
)

# ============================================================
# 35. FINAL CONSOLE RESULTS
# ============================================================

print("\n" + "=" * 65)
print("FINAL MACHINE LEARNING RESULTS")
print("=" * 65)

print(report)

print("\nCUSTOMER SEGMENT SUMMARY")

print(
    profiles[[
        "Cluster",
        "Customers",
        "Average_Annual_Spend_GBP",
        "Customer_Share_Percent"
    ]].round(2).to_string(index=False)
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
