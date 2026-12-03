
# ============================================================
# MACHINE LEARNING PROJECT 4
# WINE SEGMENTATION USING HIERARCHICAL CLUSTERING
# Category: Unsupervised Learning
# Dataset: Scikit-learn Wine Dataset
# ============================================================

import time
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import sklearn

from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.decomposition import PCA

from sklearn.metrics import (
    silhouette_score,
    silhouette_samples,
    davies_bouldin_score,
    calinski_harabasz_score,
    adjusted_rand_score,
    normalized_mutual_info_score
)

from scipy.cluster.hierarchy import linkage, dendrogram

START = time.perf_counter()

OUTPUT = (
    Path.home()
    / "Documents"
    / "ML_Wine_Hierarchical_Results"
)

OUTPUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12
})

print("=" * 65)
print("WINE SEGMENTATION USING HIERARCHICAL CLUSTERING")
print("UNSUPERVISED MACHINE LEARNING")
print("=" * 65)

# ============================================================
# 1. DATASET LOADING
# ============================================================

dataset = load_wine(as_frame=True)

X = dataset.data.copy()

# Original cultivar labels are retained only for
# external evaluation after unsupervised model selection.

reference_labels = dataset.target.to_numpy()

FEATURES = X.columns.tolist()

wine = X.copy()

wine.insert(
    0,
    "Wine_ID",
    [f"WINE{i:03d}" for i in range(1, len(X) + 1)]
)

wine.to_csv(
    OUTPUT / "Wine_Dataset.csv",
    index=False
)

print("\nDATASET INFORMATION")
print("Total observations:", len(X))
print("Numerical features:", X.shape[1])
print("Missing values:", X.isna().sum().sum())
print("Duplicate feature rows:", X.duplicated().sum())

# ============================================================
# 2. DATA QUALITY ASSESSMENT
# ============================================================

quality = pd.DataFrame({
    "Feature": X.columns,
    "Data_Type": X.dtypes.astype(str).values,
    "Missing_Values": X.isna().sum().values,
    "Unique_Values": X.nunique().values,
    "Minimum": X.min().values,
    "Maximum": X.max().values
})

quality.to_csv(
    OUTPUT / "Data_Quality_Report.csv",
    index=False
)

X.describe().T.to_csv(
    OUTPUT / "Descriptive_Statistics.csv"
)

assert X.shape == (178, 13)
assert X.isna().sum().sum() == 0
assert np.isfinite(X.to_numpy()).all()

# ============================================================
# 3. FEATURE STANDARDISATION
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
# 4. HIERARCHICAL MODEL EVALUATION
# ============================================================

LINKAGES = [
    "ward",
    "complete",
    "average",
    "single"
]

evaluation_rows = []

print("\nEVALUATING HIERARCHICAL MODELS")

for method in LINKAGES:

    for k in range(2, 9):

        candidate = AgglomerativeClustering(
            n_clusters=k,
            linkage=method
        )

        labels = candidate.fit_predict(X_scaled)

        evaluation_rows.append({
            "Linkage": method,
            "Clusters": k,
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

    print("Completed linkage method:", method)

evaluation = pd.DataFrame(evaluation_rows)

evaluation = evaluation.sort_values(
    ["Silhouette_Score", "Davies_Bouldin_Index"],
    ascending=[False, True]
).reset_index(drop=True)

evaluation.to_csv(
    OUTPUT / "Cluster_Evaluation_Results.csv",
    index=False
)

best_method = str(evaluation.iloc[0]["Linkage"])
best_k = int(evaluation.iloc[0]["Clusters"])

print("\nBEST MODEL CONFIGURATION")
print("Selected linkage:", best_method)
print("Selected clusters:", best_k)

# ============================================================
# 5. FINAL HIERARCHICAL MODEL
# ============================================================

model = AgglomerativeClustering(
    n_clusters=best_k,
    linkage=best_method
)

final_labels = model.fit_predict(X_scaled)

wine["Cluster"] = final_labels

silhouette = silhouette_score(
    X_scaled,
    final_labels
)

db_index = davies_bouldin_score(
    X_scaled,
    final_labels
)

ch_score = calinski_harabasz_score(
    X_scaled,
    final_labels
)

# ============================================================
# 6. EXTERNAL REFERENCE EVALUATION
# ============================================================

# Reference cultivar labels are introduced only
# after final model selection.
# They were not used as clustering features.

ari = adjusted_rand_score(
    reference_labels,
    final_labels
)

nmi = normalized_mutual_info_score(
    reference_labels,
    final_labels
)

wine["Reference_Cultivar"] = reference_labels

wine.to_csv(
    OUTPUT / "Wine_Cluster_Assignments.csv",
    index=False
)

comparison = pd.crosstab(
    wine["Reference_Cultivar"],
    wine["Cluster"]
)

comparison.to_csv(
    OUTPUT / "Cluster_vs_Reference_Cultivar.csv"
)

# ============================================================
# 7. CLUSTER PROFILING
# ============================================================

profiles = wine.groupby("Cluster")[
    FEATURES
].mean()

counts = wine.groupby("Cluster").size()

profiles.insert(
    0,
    "Observations",
    counts
)

profiles.insert(
    1,
    "Share_Percent",
    counts / len(wine) * 100
)

profiles.to_csv(
    OUTPUT / "Wine_Cluster_Profiles.csv"
)

scaled_frame = pd.DataFrame(
    X_scaled,
    columns=FEATURES
)

scaled_frame["Cluster"] = final_labels

scaled_profiles = scaled_frame.groupby(
    "Cluster"
)[FEATURES].mean()

scaled_profiles.to_csv(
    OUTPUT / "Standardised_Cluster_Profiles.csv"
)

# ============================================================
# 8. PRINCIPAL COMPONENT ANALYSIS
# ============================================================

pca = PCA(n_components=2)

coordinates = pca.fit_transform(X_scaled)

pca_report = pd.DataFrame({
    "Wine_ID": wine["Wine_ID"],
    "PC1": coordinates[:, 0],
    "PC2": coordinates[:, 1],
    "Cluster": final_labels,
    "Reference_Cultivar": reference_labels
})

pca_report.to_csv(
    OUTPUT / "PCA_Wine_Coordinates.csv",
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

pca_loadings = pd.DataFrame(
    pca.components_.T,
    index=FEATURES,
    columns=["PC1", "PC2"]
)

pca_loadings.to_csv(
    OUTPUT / "PCA_Feature_Loadings.csv"
)

# ============================================================
# 9. HIERARCHICAL LINKAGE MATRIX
# ============================================================

linkage_matrix = linkage(
    X_scaled,
    method=best_method,
    metric="euclidean"
)

pd.DataFrame(
    linkage_matrix,
    columns=[
        "Child_1",
        "Child_2",
        "Distance",
        "Observation_Count"
    ]
).to_csv(
    OUTPUT / "Hierarchical_Linkage_Matrix.csv",
    index=False
)

# ============================================================
# 10. INDIVIDUAL SILHOUETTE ANALYSIS
# ============================================================

individual_scores = silhouette_samples(
    X_scaled,
    final_labels
)

pd.DataFrame({
    "Wine_ID": wine["Wine_ID"],
    "Cluster": final_labels,
    "Silhouette_Score": individual_scores
}).to_csv(
    OUTPUT / "Individual_Silhouette_Scores.csv",
    index=False
)

# ============================================================
# 11. FINAL PERFORMANCE METRICS
# ============================================================

metrics = pd.DataFrame({
    "Metric": [
        "Selected_Linkage",
        "Selected_Clusters",
        "Silhouette_Score",
        "Davies_Bouldin_Index",
        "Calinski_Harabasz_Score",
        "Adjusted_Rand_Index",
        "Normalised_Mutual_Information",
        "PCA_Explained_Variance"
    ],
    "Value": [
        best_method,
        best_k,
        silhouette,
        db_index,
        ch_score,
        ari,
        nmi,
        pca.explained_variance_ratio_.sum()
    ]
})

metrics.to_csv(
    OUTPUT / "Final_Clustering_Metrics.csv",
    index=False
)

correlation = X.corr()

correlation.to_csv(
    OUTPUT / "Feature_Correlation.csv"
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
# 13. SILHOUETTE COMPARISON
# ============================================================

plt.figure()

for method in LINKAGES:

    subset = evaluation[
        evaluation["Linkage"] == method
    ].sort_values("Clusters")

    plt.plot(
        subset["Clusters"],
        subset["Silhouette_Score"],
        marker="o",
        label=method.title()
    )

plt.title("Hierarchical Clustering Silhouette Comparison")
plt.xlabel("Number of Clusters")
plt.ylabel("Silhouette Score")
plt.legend()

save_chart("01_Silhouette_Comparison.png")

# ============================================================
# 14. DAVIES-BOULDIN COMPARISON
# ============================================================

plt.figure()

for method in LINKAGES:

    subset = evaluation[
        evaluation["Linkage"] == method
    ].sort_values("Clusters")

    plt.plot(
        subset["Clusters"],
        subset["Davies_Bouldin_Index"],
        marker="o",
        label=method.title()
    )

plt.title("Davies-Bouldin Index Comparison")
plt.xlabel("Number of Clusters")
plt.ylabel("Index - Lower Is Better")
plt.legend()

save_chart("02_Davies_Bouldin_Comparison.png")

# ============================================================
# 15. CALINSKI-HARABASZ COMPARISON
# ============================================================

plt.figure()

for method in LINKAGES:

    subset = evaluation[
        evaluation["Linkage"] == method
    ].sort_values("Clusters")

    plt.plot(
        subset["Clusters"],
        subset["Calinski_Harabasz_Score"],
        marker="o",
        label=method.title()
    )

plt.title("Calinski-Harabasz Score Comparison")
plt.xlabel("Number of Clusters")
plt.ylabel("Score - Higher Is Better")
plt.legend()

save_chart("03_Calinski_Harabasz_Comparison.png")

# ============================================================
# 16. HIERARCHICAL DENDROGRAM
# ============================================================

plt.figure(figsize=(14, 8))

dendrogram(
    linkage_matrix,
    truncate_mode="lastp",
    p=30,
    show_leaf_counts=True
)

plt.title(
    "Hierarchical Dendrogram - "
    + best_method.title() + " Linkage"
)

plt.xlabel("Observations or Merged Groups")
plt.ylabel("Linkage Distance")

save_chart("04_Hierarchical_Dendrogram.png")

# ============================================================
# 17. PCA CLUSTER VISUALISATION
# ============================================================

plt.figure()

for cluster in range(best_k):

    mask = final_labels == cluster

    plt.scatter(
        coordinates[mask, 0],
        coordinates[mask, 1],
        alpha=0.8,
        label=f"Cluster {cluster}"
    )

plt.title("Wine Segmentation - PCA Projection")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()

save_chart("05_PCA_Cluster_Visualisation.png")

# ============================================================
# 18. REFERENCE CULTIVAR VISUALISATION
# ============================================================

plt.figure()

for cultivar in np.unique(reference_labels):

    mask = reference_labels == cultivar

    plt.scatter(
        coordinates[mask, 0],
        coordinates[mask, 1],
        alpha=0.8,
        label=f"Cultivar {cultivar}"
    )

plt.title("Reference Cultivars - PCA Projection")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()

save_chart("06_PCA_Reference_Cultivars.png")

# ============================================================
# 19. CLUSTER COUNTS
# ============================================================

plt.figure()

bars = plt.bar(
    counts.index.astype(str),
    counts.values,
    color="#2563eb"
)

plt.bar_label(bars)

plt.title("Wine Observations by Cluster")
plt.xlabel("Cluster")
plt.ylabel("Observations")

save_chart("07_Cluster_Counts.png")

# ============================================================
# 20. STANDARDISED CLUSTER PROFILE HEATMAP
# ============================================================

plt.figure(figsize=(14, 7))

plt.imshow(
    scaled_profiles.to_numpy(),
    cmap="coolwarm",
    aspect="auto"
)

plt.colorbar(
    label="Standardised Feature Mean"
)

plt.xticks(
    range(len(FEATURES)),
    FEATURES,
    rotation=45,
    ha="right"
)

plt.yticks(
    range(best_k),
    [f"Cluster {i}" for i in scaled_profiles.index]
)

for i in range(best_k):

    for j in range(len(FEATURES)):

        plt.text(
            j,
            i,
            f"{scaled_profiles.iloc[i, j]:.1f}",
            ha="center",
            va="center",
            fontsize=8
        )

plt.title("Standardised Wine Cluster Profiles")

save_chart("08_Cluster_Profile_Heatmap.png")

# ============================================================
# 21. CLUSTER VS REFERENCE HEATMAP
# ============================================================

plt.figure()

plt.imshow(
    comparison.to_numpy(),
    cmap="Blues",
    aspect="auto"
)

plt.colorbar(label="Observations")

plt.xticks(
    range(len(comparison.columns)),
    comparison.columns
)

plt.yticks(
    range(len(comparison.index)),
    comparison.index
)

for i in range(comparison.shape[0]):

    for j in range(comparison.shape[1]):

        plt.text(
            j,
            i,
            str(comparison.iloc[i, j]),
            ha="center",
            va="center"
        )

plt.title("Clusters vs Reference Cultivars")
plt.xlabel("Discovered Cluster")
plt.ylabel("Reference Cultivar")

save_chart("09_Cluster_Reference_Comparison.png")

# ============================================================
# 22. SILHOUETTE DISTRIBUTION
# ============================================================

plt.figure()

plt.hist(
    individual_scores,
    bins=20,
    color="#0d9488",
    edgecolor="white"
)

plt.axvline(
    silhouette,
    color="red",
    linestyle="--",
    label="Mean Silhouette"
)

plt.title("Individual Silhouette Score Distribution")
plt.xlabel("Silhouette Score")
plt.ylabel("Observations")
plt.legend()

save_chart("10_Silhouette_Distribution.png")

# ============================================================
# 23. FEATURE CORRELATION HEATMAP
# ============================================================

plt.figure(figsize=(13, 10))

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
    rotation=45,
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
            va="center",
            fontsize=7
        )

plt.title("Wine Feature Correlation Matrix")

save_chart("11_Feature_Correlation.png")

# ============================================================
# 24. PCA EXPLAINED VARIANCE
# ============================================================

plt.figure()

bars = plt.bar(
    ["PC1", "PC2"],
    pca.explained_variance_ratio_ * 100,
    color=["#2563eb", "#0d9488"]
)

plt.bar_label(bars, fmt="%.2f%%")

plt.title("PCA Explained Variance")
plt.ylabel("Explained Variance Percentage")

save_chart("12_PCA_Explained_Variance.png")

# ============================================================
# 25. FEATURE DISTRIBUTIONS
# ============================================================

fig, axes = plt.subplots(
    4,
    4,
    figsize=(16, 12)
)

for ax, feature in zip(axes.flat, FEATURES):

    ax.hist(
        X[feature],
        bins=15,
        color="#2563eb",
        edgecolor="white"
    )

    ax.set_title(feature)

for ax in list(axes.flat)[len(FEATURES):]:

    ax.set_visible(False)

fig.suptitle(
    "Wine Chemical Feature Distributions",
    fontsize=18
)

save_chart("13_Feature_Distributions.png")

# ============================================================
# 26. ALCOHOL VS FLAVANOIDS
# ============================================================

plt.figure()

for cluster in range(best_k):

    subset = wine[wine["Cluster"] == cluster]

    plt.scatter(
        subset["alcohol"],
        subset["flavanoids"],
        alpha=0.8,
        label=f"Cluster {cluster}"
    )

plt.title("Alcohol vs Flavanoids by Cluster")
plt.xlabel("Alcohol")
plt.ylabel("Flavanoids")
plt.legend()

save_chart("14_Alcohol_vs_Flavanoids.png")

# ============================================================
# 27. INDEPENDENT NUMERICAL VALIDATION
# ============================================================

checks = [
    ("Dataset record count",
     len(X) == 178),

    ("Predictor feature count",
     X.shape[1] == 13),

    ("Unique wine identifiers",
     wine["Wine_ID"].is_unique),

    ("Missing values",
     X.isna().sum().sum() == 0),

    ("Finite feature values",
     np.isfinite(X.to_numpy()).all()),

    ("Reference labels excluded from features",
     "target" not in X.columns
     and "Reference_Cultivar" not in X.columns),

    ("Standardised feature means",
     np.allclose(X_scaled.mean(axis=0), 0)),

    ("Standardised feature standard deviations",
     np.allclose(X_scaled.std(axis=0), 1)),

    ("Candidate model count",
     len(evaluation) == 28),

    ("Selected cluster count",
     len(np.unique(final_labels)) == best_k),

    ("All observations assigned",
     len(final_labels) == len(X)),

    ("Cluster count reconciliation",
     counts.sum() == len(X)),

    ("Cluster share reconciliation",
     np.isclose(
         profiles["Share_Percent"].sum(),
         100
     )),

    ("Silhouette score range",
     -1 <= silhouette <= 1),

    ("Silhouette reconciliation",
     np.isclose(
         individual_scores.mean(),
         silhouette
     )),

    ("Davies-Bouldin index range",
     db_index >= 0),

    ("Calinski-Harabasz score range",
     ch_score >= 0),

    ("Adjusted Rand index range",
     -1 <= ari <= 1),

    ("Normalised mutual information range",
     0 <= nmi <= 1),

    ("Reference comparison reconciliation",
     comparison.to_numpy().sum() == len(X)),

    ("PCA coordinate dimensions",
     coordinates.shape == (178, 2)),

    ("PCA explained variance range",
     0 < pca.explained_variance_ratio_.sum() <= 1),

    ("Linkage matrix dimensions",
     linkage_matrix.shape == (177, 4)),

    ("Final hierarchy observation count",
     int(linkage_matrix[-1, 3]) == len(X)),

    ("Model selection verification",
     np.isclose(
         silhouette,
         evaluation["Silhouette_Score"].max()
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
), "One or more numerical validation tests failed."

# ============================================================
# 28. MODEL AND PREPROCESSING PERSISTENCE
# ============================================================

# AgglomerativeClustering does not provide a standard
# predict method for unseen observations.
# Save the fitted model and original assignments
# for reproducibility and inspection.

model_bundle = {
    "model": model,
    "scaler": scaler,
    "pca": pca,
    "features": FEATURES,
    "selected_linkage": best_method,
    "selected_clusters": best_k,
    "original_labels": final_labels.copy()
}

model_path = (
    OUTPUT / "Hierarchical_Clustering_Model.joblib"
)

joblib.dump(model_bundle, model_path)

reloaded = joblib.load(model_path)

assert np.array_equal(
    reloaded["model"].labels_,
    final_labels
)

assert np.array_equal(
    reloaded["original_labels"],
    final_labels
)

assert np.allclose(
    reloaded["scaler"].transform(X),
    X_scaled
)

assert np.allclose(
    reloaded["pca"].transform(X_scaled),
    coordinates
)

print("\nSAVED MODEL VERIFICATION PASSED")

# ============================================================
# 29. DATASET DOCUMENTATION
# ============================================================

source_text = (
    "Dataset: Scikit-learn Wine Dataset\n"
    "Original source: UCI Wine Dataset\n"
    "Observations: 178\n"
    "Numerical features: 13\n"
    "Reference cultivars: 3\n\n"
    "The original cultivar labels were excluded "
    "from model training and selection.\n"
    "Reference labels were used only for "
    "post-selection external agreement evaluation.\n\n"
    "Dataset reference:\n"
    "https://scikit-learn.org/stable/modules/"
    "generated/sklearn.datasets.load_wine.html"
    "\n\n"
    + dataset.DESCR
)

(OUTPUT / "Dataset_Source.txt").write_text(
    source_text,
    encoding="utf-8"
)

# ============================================================
# 30. METHODOLOGY DOCUMENTATION
# ============================================================

methodology = """
HIERARCHICAL CLUSTERING METHODOLOGY

The Wine dataset contains chemical measurements
from wines associated with three reference cultivars.

All 13 numerical chemical features were standardised.

Four hierarchical linkage methods were evaluated:
Ward, Complete, Average and Single.

Seven candidate cluster sizes were evaluated
for each linkage method, from 2 to 8 clusters.

The final model was selected using the highest
silhouette score, with the Davies-Bouldin index
used as a secondary ordering criterion.

The reference cultivar labels were not used
during clustering or model selection.

Adjusted Rand Index and Normalised Mutual
Information were calculated after model selection
to assess agreement with reference cultivars.

PCA was used for two-dimensional visualisation,
not as the input to the final clustering model.

The fitted hierarchical model does not provide
a standard prediction method for unseen records.

The analysis is exploratory and does not establish
commercial wine quality, price or consumer preference.

Educational use only.
"""

(OUTPUT / "Clustering_Methodology.txt").write_text(
    methodology.strip(),
    encoding="utf-8"
)

# ============================================================
# 31. EXECUTION PERFORMANCE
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
# 32. FINAL PERFORMANCE REPORT
# ============================================================

report_lines = [
    "WINE SEGMENTATION - HIERARCHICAL CLUSTERING",
    "UNSUPERVISED MACHINE LEARNING",
    "=" * 55,
    f"Total observations: {len(X)}",
    f"Numerical features: {X.shape[1]}",
    f"Candidate models: {len(evaluation)}",
    f"Selected linkage: {best_method}",
    f"Selected clusters: {best_k}",
    f"Silhouette score: {silhouette:.4f}",
    f"Davies-Bouldin index: {db_index:.4f}",
    f"Calinski-Harabasz score: {ch_score:.4f}",
    f"Adjusted Rand index: {ari:.4f}",
    f"Normalised mutual information: {nmi:.4f}",
    f"PCA explained variance: "
    f"{pca.explained_variance_ratio_.sum():.2%}",
    f"Numerical validation: "
    f"{passed_count}/{len(checks)} passed",
    "Saved model verification: PASSED",
    f"Execution time: {elapsed:.2f} seconds",
    f"Scikit-learn version: {sklearn.__version__}",
    "",
    "LIMITATIONS",
    "Small historical benchmark dataset.",
    "Internal clustering scores are not accuracy.",
    "Reference agreement is not independent "
    "out-of-sample validation.",
    "No commercial wine quality prediction.",
    "No standard prediction method for unseen "
    "observations in the fitted hierarchical model.",
    "Educational use only."
]

report = "\n".join(report_lines)

(OUTPUT / "Model_Performance_Report.txt").write_text(
    report,
    encoding="utf-8"
)

# ============================================================
# 33. FINAL CONSOLE RESULTS
# ============================================================

print("\nCLUSTER COUNTS")
print(counts.to_string())

print("\nALL NUMERICAL VALIDATION TESTS PASSED")

print("\nOutput folder:")
print(OUTPUT)

print(
    "\nFiles currently in output folder:",
    sum(p.is_file() for p in OUTPUT.iterdir())
)

print("\n" + "=" * 65)

# Compact summary for final verification.

print("\n".join(report_lines[3:17]))

print(
    "\nMACHINE LEARNING PROJECT "
    "COMPLETED SUCCESSFULLY"
)
