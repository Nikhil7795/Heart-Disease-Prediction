import streamlit as st
import pandas as pd
import joblib

model = joblib.load("heart_model.pkl")

st.title("Heart Disease Prediction")

st.write("Enter patient clinical details below:")

age = st.number_input("Age", 18, 100, 52)
sex = st.selectbox("Gender (0 = Female, 1 = Male)", [0,1])
cp = st.selectbox("Chest Pain Type (0–3)", [0,1,2,3])
trestbps = st.number_input("Resting Blood Pressure", 80, 200, 125)
chol = st.number_input("Cholesterol", 100, 600, 212)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (1 = True)", [0,1])
restecg = st.selectbox("Rest ECG (0–2)", [0,1,2])
thalach = st.number_input("Max Heart Rate Achieved", 60, 220, 168)
exang = st.selectbox("Exercise Induced Angina", [0,1])
oldpeak = st.number_input("Oldpeak", 0.0, 6.0, 1.0)
slope = st.selectbox("Slope (0–2)", [0,1,2])
ca = st.selectbox("Number of Major Vessels (0–4)", [0,1,2,3,4])
thal = st.selectbox("Thal (0–3)", [0,1,2,3])

if st.button("Predict Heart Disease Risk"):

    input_df = pd.DataFrame([[
        age, sex, cp, trestbps, chol, fbs,
        restecg, thalach, exang, oldpeak,
        slope, ca, thal
    ]], columns=[
        'age','sex','cp','trestbps','chol','fbs',
        'restecg','thalach','exang','oldpeak',
        'slope','ca','thal'
    ])

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    if prediction == 1:
        st.error(f"High Risk of Heart Disease\nProbability: {probability:.2f}")
    else:
        st.success(f"Low Risk of Heart Disease\nProbability: {probability:.2f}")
