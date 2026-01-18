import streamlit as st
import numpy as np
import joblib

model = joblib.load("model.pkl")

st.set_page_config(page_title="Loan Prediction App", layout="centered")
st.title("🏦 Loan Approval Prediction System")

# -------------------------------
# NUMERIC INPUTS
# -------------------------------
Applicant_Income = st.number_input("Applicant Income", min_value=0.0)
Coapplicant_Income = st.number_input("Coapplicant Income", min_value=0.0)
Age = st.number_input("Age", min_value=18, max_value=100)
Dependents = st.number_input("Number of Dependents", min_value=0, max_value=20)
Credit_Score = st.slider("Credit Score", 300, 900)
Existing_Loans = st.number_input("Existing Loans", min_value=0, max_value=10)
DTI_Ratio = st.slider("DTI Ratio (%)", 0.0, 100.0)
Savings = st.number_input("Savings Amount", min_value=0.0)
Collateral_Value = st.number_input("Collateral Value", min_value=0.0)
Loan_Amount = st.number_input("Loan Amount", min_value=0.0)
Loan_Term = st.number_input("Loan Term (Months)", min_value=6, max_value=360)

# -------------------------------
# CATEGORICAL INPUTS
# -------------------------------
st.subheader("Personal & Employment Details")

Education_Level = st.selectbox(
    "Education Level",
    ["Graduate", "Not Graduate"]
)

Employment_Status = st.selectbox(
    "Employment Status",
    ["Salaried", "Self-employed", "Unemployed"]
)

Marital_Status = st.selectbox(
    "Marital Status",
    ["Single", "Married"]
)

Loan_Purpose = st.selectbox(
    "Loan Purpose",
    ["Car", "Education", "Home", "Personal"]
)

Property_Area = st.selectbox(
    "Property Area",
    ["Rural", "Semiurban", "Urban"]
)

Gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

Employer_Category = st.selectbox(
    "Employer Category",
    ["Government", "MNC", "Private", "Unemployed"]
)

# -------------------------------
# ONE-HOT ENCODING
# -------------------------------

Education_Level_Graduate = 1 if Education_Level == "Graduate" else 0

Employment_Status_Salaried = 1 if Employment_Status == "Salaried" else 0
Employment_Status_Self_employed = 1 if Employment_Status == "Self-employed" else 0
Employment_Status_Unemployed = 1 if Employment_Status == "Unemployed" else 0

Marital_Status_Single = 1 if Marital_Status == "Single" else 0

Loan_Purpose_Car = 1 if Loan_Purpose == "Car" else 0
Loan_Purpose_Education = 1 if Loan_Purpose == "Education" else 0
Loan_Purpose_Home = 1 if Loan_Purpose == "Home" else 0
Loan_Purpose_Personal = 1 if Loan_Purpose == "Personal" else 0

Property_Area_Semiurban = 1 if Property_Area == "Semiurban" else 0
Property_Area_Urban = 1 if Property_Area == "Urban" else 0

Gender_Male = 1 if Gender == "Male" else 0

Employer_Category_Government = 1 if Employer_Category == "Government" else 0
Employer_Category_MNC = 1 if Employer_Category == "MNC" else 0
Employer_Category_Private = 1 if Employer_Category == "Private" else 0
Employer_Category_Unemployed = 1 if Employer_Category == "Unemployed" else 0

# -------------------------------
# PREDICTION
# -------------------------------
if st.button("🔮 Predict Loan Status"):

    input_data = np.array([[ 
        Applicant_Income,
        Coapplicant_Income,
        Age,
        Dependents,
        Credit_Score,
        Existing_Loans,
        DTI_Ratio,
        Savings,
        Collateral_Value,
        Loan_Amount,
        Loan_Term,
        Education_Level_Graduate,
        Employment_Status_Salaried,
        Employment_Status_Self_employed,
        Employment_Status_Unemployed,
        Marital_Status_Single,
        Loan_Purpose_Car,
        Loan_Purpose_Education,
        Loan_Purpose_Home,
        Loan_Purpose_Personal,
        Property_Area_Semiurban,
        Property_Area_Urban,
        Gender_Male,
        Employer_Category_Government,
        Employer_Category_MNC,
        Employer_Category_Private,
        Employer_Category_Unemployed
        
    ]])

    st.write(input_data)

    prediction = model.predict(input_data)
    st.write(prediction)
    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")
