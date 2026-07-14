import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.title("📊 Credit Risk Dashboard")

# ==========================================
# Load Dataset
# ==========================================

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "cs-training.csv"

df = pd.read_csv(DATA_PATH)

# Remove unnamed index column if present
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# ==========================================
# Dataset Overview
# ==========================================

st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Rows", len(df))
col2.metric("Columns", len(df.columns))
col3.metric("Missing Values", int(df.isnull().sum().sum()))
col4.metric(
    "Default Rate",
    f"{df['SeriousDlqin2yrs'].mean()*100:.2f}%"
)

st.write("---")

# ==========================================
# Age Distribution
# ==========================================

st.subheader("Age Distribution")

fig = px.histogram(
    df,
    x="age",
    nbins=40,
    title="Age Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Monthly Income
# ==========================================

st.subheader("Monthly Income Distribution")

income = df["MonthlyIncome"].dropna()

fig = px.histogram(
    income,
    nbins=50,
    title="Monthly Income Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Default vs Non Default
# ==========================================

st.subheader("Loan Default Distribution")

risk = (
    df["SeriousDlqin2yrs"]
    .value_counts()
    .rename(index={0: "No Default", 1: "Default"})
    .reset_index()
)

risk.columns = ["Risk", "Count"]

fig = px.pie(
    risk,
    names="Risk",
    values="Count",
    hole=0.45
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Correlation Heatmap
# ==========================================

st.subheader("Feature Correlation")

corr = df.corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Missing Values
# ==========================================

st.subheader("Missing Values")

missing = df.isnull().sum()
missing = missing[missing > 0]

if len(missing) == 0:

    st.success("✅ No Missing Values")

else:

    st.dataframe(
        missing.reset_index().rename(
            columns={
                "index": "Column",
                0: "Missing Values"
            }
        ),
        use_container_width=True
    )