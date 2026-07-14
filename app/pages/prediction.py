import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from pathlib import Path

# =====================================================
# PAGE TITLE
# =====================================================

st.title("🤖 Credit Risk Prediction")

# =====================================================
# LOAD MODEL
# =====================================================

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "credit_risk_model.pkl"

model = joblib.load(MODEL_PATH)

st.success("✅ Model Loaded Successfully")

st.write("### Enter Customer Details")

# =====================================================
# USER INPUTS
# =====================================================

col1, col2 = st.columns(2)

with col1:

    RevolvingUtilizationOfUnsecuredLines = st.number_input(
        "Revolving Utilization",
        min_value=0.0,
        value=0.50
    )

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=110,
        value=35
    )

    NumberOfTime30_59DaysPastDueNotWorse = st.number_input(
        "30-59 Days Past Due",
        min_value=0,
        value=0
    )

    DebtRatio = st.number_input(
        "Debt Ratio",
        min_value=0.0,
        value=0.30
    )

    MonthlyIncome = st.number_input(
        "Monthly Income",
        min_value=0,
        value=50000
    )

with col2:

    NumberOfOpenCreditLinesAndLoans = st.number_input(
        "Open Credit Lines",
        min_value=0,
        value=5
    )

    NumberOfTimes90DaysLate = st.number_input(
        "90 Days Late",
        min_value=0,
        value=0
    )

    NumberRealEstateLoansOrLines = st.number_input(
        "Real Estate Loans",
        min_value=0,
        value=1
    )

    NumberOfTime60_89DaysPastDueNotWorse = st.number_input(
        "60-89 Days Past Due",
        min_value=0,
        value=0
    )

    NumberOfDependents = st.number_input(
        "Dependents",
        min_value=0,
        value=1
    )

# =====================================================
# PREDICT BUTTON
# =====================================================

if st.button("🚀 Predict Credit Risk"):

    input_df = pd.DataFrame([{
        "RevolvingUtilizationOfUnsecuredLines": RevolvingUtilizationOfUnsecuredLines,
        "age": age,
        "NumberOfTime30-59DaysPastDueNotWorse": NumberOfTime30_59DaysPastDueNotWorse,
        "DebtRatio": DebtRatio,
        "MonthlyIncome": MonthlyIncome,
        "NumberOfOpenCreditLinesAndLoans": NumberOfOpenCreditLinesAndLoans,
        "NumberOfTimes90DaysLate": NumberOfTimes90DaysLate,
        "NumberRealEstateLoansOrLines": NumberRealEstateLoansOrLines,
        "NumberOfTime60-89DaysPastDueNotWorse": NumberOfTime60_89DaysPastDueNotWorse,
        "NumberOfDependents": NumberOfDependents
    }])

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    credit_score = int((1 - probability) * 600 + 300)

    st.divider()

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("🔴 High Credit Risk")
    else:
        st.success("🟢 Low Credit Risk")

    c1, c2 = st.columns(2)

    with c1:
        st.metric(
            "Probability of Default",
            f"{probability:.2%}"
        )

    with c2:
        st.metric(
            "Estimated Credit Score",
            credit_score
        )

    st.divider()

    st.subheader("📊 Risk Meter")

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=probability * 100,
            title={"text": "Risk (%)"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "darkred"},
                "steps": [
                    {"range": [0, 20], "color": "#4CAF50"},
                    {"range": [20, 40], "color": "#FFC107"},
                    {"range": [40, 100], "color": "#F44336"},
                ],
            },
        )
    )

    st.plotly_chart(gauge, use_container_width=True)

    st.divider()

    st.subheader("🏦 Loan Recommendation")

    if probability < 0.20:
        st.success("✅ Loan Recommended")

    elif probability < 0.40:
        st.warning("🟡 Manual Review Recommended")

    else:
        st.error("❌ Loan Not Recommended")

    st.divider()

    st.subheader("🤖 AI Decision Summary")

    if prediction == 0:

        st.success(
            f"""
Customer appears financially stable.

• Estimated Credit Score: **{credit_score}**

• Default Probability: **{probability:.2%}**

• Recommendation: **Approve Loan**
"""
        )

    else:

        st.error(
            f"""
Customer appears to be a higher credit risk.

• Estimated Credit Score: **{credit_score}**

• Default Probability: **{probability:.2%}**

• Recommendation: **Do Not Approve Loan**
"""
        )