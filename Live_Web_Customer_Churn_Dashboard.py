# LIVE WEB PROJECT 2
# Customer Churn Interactive Web Dashboard

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Customer Churn Interactive Web Dashboard")
st.caption("Live Web Project 2 | Customer Retention Analytics")

SOURCE = (
    "https://raw.githubusercontent.com/"
    "IBM/telco-customer-churn-on-icp4d/"
    "master/data/Telco-Customer-Churn.csv"
)

@st.cache_data
def load_data(source):
    return pd.read_csv(source)

uploaded = st.sidebar.file_uploader(
    "Upload alternative Telco CSV",
    type=["csv"]
)

try:
    if uploaded is not None:
        df = pd.read_csv(uploaded)
        source_name = "User-uploaded Telco CSV"
    else:
        df = load_data(SOURCE)
        source_name = SOURCE
except Exception as error:
    st.error(f"Dataset could not be loaded: {error}")
    st.info("Upload the Telco Customer Churn CSV using the sidebar.")
    st.stop()

df.columns = df.columns.str.strip()

required = [
    "customerID", "Churn", "Contract",
    "InternetService", "PaymentMethod",
    "tenure", "MonthlyCharges", "TotalCharges"
]

missing = [c for c in required if c not in df.columns]

if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()

original_records = len(df)

df["Churn"] = df["Churn"].astype("string").str.strip()
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)
df["MonthlyCharges"] = pd.to_numeric(
    df["MonthlyCharges"], errors="coerce"
)
df["tenure"] = pd.to_numeric(
    df["tenure"], errors="coerce"
)

missing_charges = int(df["TotalCharges"].isna().sum())

df = df.dropna(subset=[
    "customerID", "Contract", "InternetService",
    "PaymentMethod", "tenure", "MonthlyCharges"
])

df = df[df["Churn"].isin(["Yes", "No"])]
df = df.drop_duplicates(subset="customerID").copy()

df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

df["Tenure Group"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, float("inf")],
    labels=["0-12 months", "13-24 months",
            "25-48 months", "49+ months"]
)

st.sidebar.header("Dashboard Filters")

contracts = sorted(df["Contract"].unique())
services = sorted(df["InternetService"].unique())
payments = sorted(df["PaymentMethod"].unique())

selected_contracts = st.sidebar.multiselect(
    "Contract Type", contracts, default=contracts
)

selected_services = st.sidebar.multiselect(
    "Internet Service", services, default=services
)

selected_payments = st.sidebar.multiselect(
    "Payment Method", payments, default=payments
)

filtered = df[
    df["Contract"].isin(selected_contracts)
    & df["InternetService"].isin(selected_services)
    & df["PaymentMethod"].isin(selected_payments)
].copy()

if filtered.empty:
    st.warning("No customers match the selected filters.")
    st.stop()

total = len(filtered)
churned = int(filtered["ChurnFlag"].sum())
retained = total - churned
churn_rate = churned / total * 100

average_charge = filtered["MonthlyCharges"].mean()

churned_charges = filtered.loc[
    filtered["ChurnFlag"] == 1, "MonthlyCharges"
].sum()

st.header("Key Performance Indicators")

a, b, c, d = st.columns(4)

a.metric("Total Customers", f"{total:,}")
b.metric("Customers Churned", f"{churned:,}")
c.metric("Customers Retained", f"{retained:,}")
d.metric("Churn Rate", f"{churn_rate:.2f}%")

e, f = st.columns(2)

e.metric(
    "Average Monthly Charge",
    f"${average_charge:,.2f}"
)

f.metric(
    "Churned Customers' Monthly Charges",
    f"${churned_charges:,.2f}"
)

st.divider()

def churn_summary(column):
    result = filtered.groupby(
        column, observed=True
    ).agg(
        Customers=("customerID", "count"),
        Churned=("ChurnFlag", "sum")
    )

    result["Churn Rate (%)"] = (
        result["Churned"] / result["Customers"] * 100
    )

    return result

contract_summary = churn_summary("Contract")
service_summary = churn_summary("InternetService")
payment_summary = churn_summary("PaymentMethod")
tenure_summary = churn_summary("Tenure Group")

left, right = st.columns(2)

with left:
    st.subheader("Churn Rate by Contract")
    st.bar_chart(contract_summary["Churn Rate (%)"])

with right:
    st.subheader("Churn Rate by Internet Service")
    st.bar_chart(service_summary["Churn Rate (%)"])

left, right = st.columns(2)

with left:
    st.subheader("Churn Rate by Payment Method")
    st.bar_chart(payment_summary["Churn Rate (%)"])

with right:
    st.subheader("Churn Rate by Tenure")
    st.bar_chart(tenure_summary["Churn Rate (%)"])

st.divider()

st.header("Customer Retention Insights")

highest_contract = contract_summary[
    "Churn Rate (%)"
].idxmax()

highest_service = service_summary[
    "Churn Rate (%)"
].idxmax()

highest_payment = payment_summary[
    "Churn Rate (%)"
].idxmax()

st.write(
    f"Highest churn contract type: **{highest_contract}**"
)

st.write(
    f"Highest churn internet service: **{highest_service}**"
)

st.write(
    f"Highest churn payment method: **{highest_payment}**"
)

st.write(f"Overall selected churn rate: **{churn_rate:.2f}%**")

st.info(
    "Prioritise retention initiatives for customer groups "
    "with higher observed churn rates. These associations "
    "do not establish causation."
)

st.header("Contract Performance Summary")
st.dataframe(contract_summary.round(2))

st.header("Filtered Customer Records")

display_columns = [
    "Contract", "InternetService", "PaymentMethod",
    "tenure", "MonthlyCharges", "TotalCharges", "Churn"
]

st.dataframe(
    filtered[display_columns],
    hide_index=True
)

st.download_button(
    "Download Filtered Customer Data",
    data=filtered[display_columns].to_csv(
        index=False
    ).encode("utf-8"),
    file_name="filtered_customer_churn.csv",
    mime="text/csv"
)

with st.expander("Numerical Validation", expanded=True):

    checks = {
        "Customer count reconciliation":
            churned + retained == total,

        "Contract churn reconciliation":
            contract_summary["Churned"].sum() == churned,

        "Internet service churn reconciliation":
            service_summary["Churned"].sum() == churned,

        "Payment method churn reconciliation":
            payment_summary["Churned"].sum() == churned,

        "Tenure churn reconciliation":
            tenure_summary["Churned"].sum() == churned
    }

    for name, passed in checks.items():
        if passed:
            st.success(f"{name}: PASS")
        else:
            st.error(f"{name}: FAIL")

    st.write(
        f"Validation checks passed: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    st.write("Original records:", original_records)
    st.write("Cleaned customer records:", len(df))
    st.write("Filtered customer records:", total)
    st.write(
        "Missing or invalid TotalCharges values:",
        missing_charges
    )

    st.caption(
        "Missing TotalCharges values are retained because "
        "the main churn KPIs do not depend on that field."
    )

st.divider()

st.caption(f"Data source: {source_name}")
st.caption(
    "Developed using Python, Pandas and Streamlit | 2026"
)