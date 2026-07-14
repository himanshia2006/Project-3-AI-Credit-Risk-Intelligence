import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.title("📈 Analytics")

# ==========================================
# Load Dataset
# ==========================================

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "cs-training.csv"

df = pd.read_csv(DATA_PATH)

# Remove unwanted index column if present
if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)

st.success("✅ Dataset Loaded Successfully")

# ==========================================
# Dataset Statistics
# ==========================================

st.header("Dataset Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", len(df))
col2.metric("Features", len(df.columns))
col3.metric(
    "Default Rate",
    f"{df['SeriousDlqin2yrs'].mean()*100:.2f}%"
)

st.divider()

# ==========================================
# Age Distribution
# ==========================================

st.subheader("Age Distribution")

fig = px.histogram(
    df,
    x="age",
    nbins=40,
    color_discrete_sequence=["royalblue"]
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Monthly Income Distribution
# ==========================================

st.subheader("Monthly Income Distribution")

fig = px.histogram(
    df.dropna(subset=["MonthlyIncome"]),
    x="MonthlyIncome",
    nbins=50,
    color_discrete_sequence=["green"]
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Debt Ratio
# ==========================================

st.subheader("Debt Ratio Distribution")

fig = px.box(
    df,
    y="DebtRatio",
    color_discrete_sequence=["orange"]
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Loan Default Distribution
# ==========================================

st.subheader("Loan Default Distribution")

default_df = (
    df["SeriousDlqin2yrs"]
    .value_counts()
    .rename(index={
        0: "No Default",
        1: "Default"
    })
    .reset_index()
)

default_df.columns = ["Status", "Count"]

fig = px.pie(
    default_df,
    names="Status",
    values="Count",
    hole=0.45
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Correlation Heatmap
# ==========================================

st.subheader("Correlation Heatmap")

corr = df.corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    aspect="auto"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Missing Values
# ==========================================

st.subheader("Missing Values")

missing = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

st.dataframe(missing, use_container_width=True)

# ==========================================
# Dataset Preview
# ==========================================

st.subheader("Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)