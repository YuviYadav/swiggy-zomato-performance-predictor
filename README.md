# 🍽️ Swiggy vs Zomato Restaurant Performance Predictor

An end-to-end Machine Learning web application that predicts whether **Swiggy**, **Zomato**, or **Balanced** performance works best for a restaurant based on 37 operational and financial metrics.

## 📊 Model Performance
- **Best Model:** Logistic Regression (with `StandardScaler` Pipeline)
- **Test Accuracy:** **98.69%** (1,600 unseen test restaurants)
- **Key Drivers:** Market Share (%), Monthly Orders, Platform Commission (%), Net Profit, and Monthly Revenue.

## 🚀 How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
