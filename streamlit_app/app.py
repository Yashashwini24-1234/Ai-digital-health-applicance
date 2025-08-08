import streamlit as st
import requests

st.title("Digital Health Risk Predictor")

name = st.text_input("Name")
age = st.number_input("Age", min_value=0)
bmi = st.number_input("BMI", min_value=0.0)
bp = st.number_input("Blood Pressure", min_value=0.0)

if st.button("Predict Risk"):
    payload = {
        "name": name,
        "age": age,
        "bmi": bmi,
        "bp": bp
    }
    response = requests.post("http://localhost:8000/predict", json=payload)

    if response.status_code == 200:
        risk = response.json()["risk"]
        st.success(f"Risk Level: {risk}")
    else:
        st.error("Failed to get prediction.")
