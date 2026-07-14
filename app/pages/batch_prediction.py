import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.title("📂 Batch Credit Risk Prediction")

st.write(
    """
Upload a CSV file containing customer information.
The application will predict the credit risk for every customer.
"""
)

# ==========================================
# Load Model
# ==========================================

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "credit_risk_model.pkl"

model = joblib.load(MODEL_PATH)

# ==========================================
# Upload CSV
# ==========================================

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Data")

    st.dataframe(df.head(), use_container_width=True)

    if st.button("Predict All Customers"):

        predictions = model.predict(df)

        probabilities = model.predict_proba(df)[:, 1]

        result = df.copy()

        result["Prediction"] = predictions

        result["Prediction"] = result["Prediction"].map({
            0: "Low Risk",
            1: "High Risk"
        })

        result["Default Probability"] = (
            probabilities * 100
        ).round(2)

        result["Estimated Credit Score"] = (
            (1 - probabilities) * 600 + 300
        ).astype(int)

        st.success("✅ Prediction Completed")

        st.dataframe(result, use_container_width=True)

        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Prediction Results",
            data=csv,
            file_name="credit_risk_predictions.csv",
            mime="text/csv"
        )