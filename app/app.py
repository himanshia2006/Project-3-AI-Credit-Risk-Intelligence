import streamlit as st
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="AI Credit Risk Intelligence",
    page_icon="💳",
    layout="wide"
)

with st.sidebar:

    selected = option_menu(
        "AI Credit Risk",
        [
            "Home",
            "Dashboard",
            "Prediction",
            "Batch Prediction",
            "Analytics"
        ],
        icons=[
            "house",
            "bar-chart",
            "cpu",
            "upload",
            "graph-up"
        ],
        default_index=0
    )

# ==========================
# HOME
# ==========================

if selected == "Home":

    st.title("💳 AI Credit Risk Intelligence Platform")

    st.markdown("---")

    st.markdown("""
### Welcome 👋

This application predicts whether a customer is likely to default on a loan using Machine Learning.

### Features

✅ XGBoost Model

✅ Credit Risk Prediction

✅ Credit Score Estimation

✅ Loan Recommendation

✅ Batch Prediction

✅ Interactive Dashboard

✅ Analytics

---

### Technologies Used

- Python
- Pandas
- Scikit-Learn
- XGBoost
- Streamlit
- Plotly
- Joblib

---

### Models Compared

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 93.4% |
| Random Forest | 93.6% |
| XGBoost | **93.7%** |

---

### Best Model

🏆 **XGBoost**
""")

# ==========================
# DASHBOARD
# ==========================

elif selected == "Dashboard":

    from pages import dashboard

# ==========================
# PREDICTION
# ==========================

elif selected == "Prediction":

    from pages import prediction

# ==========================
# BATCH PREDICTION
# ==========================

elif selected == "Batch Prediction":

    from pages import batch_prediction

# ==========================
# ANALYTICS
# ==========================

elif selected == "Analytics":

    from pages import analytics