# 💳 AI Credit Risk Intelligence Platform

An end-to-end Machine Learning application that predicts whether a customer is likely to default on a loan using historical financial data.

The project includes data preprocessing, exploratory data analysis (EDA), model comparison, XGBoost model training, explainable AI concepts, and a professional Streamlit web application for real-time credit risk prediction.

---

# 🚀 Features

- 📊 Interactive Dashboard
- 🤖 Credit Risk Prediction
- 💳 Estimated Credit Score
- 📈 Risk Probability Meter
- 🏦 Loan Recommendation System
- 📂 Batch CSV Prediction
- 📊 Analytics Dashboard
- 📉 Correlation Heatmap
- 📈 Interactive Charts
- 💾 Trained Model Loading using Joblib

---

# 🧠 Machine Learning Models

The following models were trained and compared:

- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

🏆 **Best Performing Model:** XGBoost

---

# 📂 Project Structure

```
Project-3-AI-Credit-Risk-Intelligence
│
├── app/
│   ├── app.py
│   ├── pages/
│   │   ├── dashboard.py
│   │   ├── prediction.py
│   │   ├── batch_prediction.py
│   │   └── analytics.py
│   ├── assets/
│   └── utils.py
│
├── data/
│   └── cs-training.csv
│
├── models/
│   └── credit_risk_model.pkl
│
├── notebook/
│   └── Credit_Risk_Intelligence.ipynb
│
├── outputs/
│
├── screenshots/
│
├── requirements.txt
│
└── README.md
```

---

# 📊 Dataset

Dataset used:

**Give Me Some Credit Dataset**

The dataset contains customer financial information such as:

- Revolving Utilization
- Age
- Debt Ratio
- Monthly Income
- Credit Lines
- Real Estate Loans
- Payment Delays
- Dependents

Target Variable:

- SeriousDlqin2yrs
    - 0 → Low Risk
    - 1 → High Risk

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Plotly
- Streamlit
- Joblib

---

# 📈 Streamlit Application

The application provides:

### 🏠 Home

Project overview and features.

### 📊 Dashboard

- Dataset statistics
- Missing values
- Age distribution
- Monthly income distribution
- Correlation heatmap

### 🤖 Prediction

- Customer information input
- Credit Risk Prediction
- Estimated Credit Score
- Loan Recommendation
- Risk Meter
- AI Decision Summary

### 📂 Batch Prediction

Upload a CSV file and predict credit risk for multiple customers.

### 📈 Analytics

Interactive visualizations for dataset exploration.

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Project-3-AI-Credit-Risk-Intelligence.git
```

Move into the project

```bash
cd Project-3-AI-Credit-Risk-Intelligence
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app/app.py
```

---

# 📷 Screenshots

Add screenshots inside the **screenshots** folder.

Suggested screenshots:

- Home
- Dashboard
- Prediction
- Batch Prediction
- Analytics

---

# 🔮 Future Improvements

- SHAP Explainability
- Authentication System
- Cloud Deployment
- REST API
- Model Monitoring
- Real-Time Database Integration

---

# 👩‍💻 Author

**Himanshi Arora**
Intern ID: CITS5135

B.Tech Electronics & Communication Engineering (With spl in CS)

Jaypee Institute of Information Technology, Noida

---

⭐ If you found this project useful, consider giving it a star.