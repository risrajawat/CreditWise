import streamlit as st
import pandas as pd
import joblib

# -------------------------
# Load Saved Objects
# -------------------------
model = joblib.load("models/loan_model.pkl")
scaler = joblib.load("models/scaler.pkl")

st.set_page_config(page_title="CreditWise", page_icon="🏦")

st.title("🏦 CreditWise")
st.subheader("Loan Approval Prediction System")

st.success("Model Loaded Successfully!")

st.markdown("---")

st.header("Applicant Details")

# -------------------------
# Numerical Inputs
# -------------------------

applicant_income = st.number_input("Applicant Income", min_value=0.0)

coapplicant_income = st.number_input("Coapplicant Income", min_value=0.0)

age = st.number_input("Age", min_value=18, max_value=100)

dependents = st.number_input("Dependents", min_value=0)

existing_loans = st.number_input("Existing Loans", min_value=0)

savings = st.number_input("Savings", min_value=0.0)

collateral_value = st.number_input("Collateral Value", min_value=0.0)

loan_amount = st.number_input("Loan Amount", min_value=0.0)

loan_term = st.number_input("Loan Term", min_value=1)

education_level = st.selectbox(
    "Education Level",
    [0,1],
    help="0 = Undergraduate, 1 = Graduate"
)

st.info("We'll connect the remaining encoded features in the next version.")

if st.button("Predict Loan Approval"):

    st.write("Prediction pipeline will run here.")