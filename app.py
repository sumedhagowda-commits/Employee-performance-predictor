import streamlit as st
import numpy as np
import pandas as pd
import joblib

from src.data_generation import generate_data
from src.preprocess import split_data

# -----------------------------
# LOAD MODEL (IMPORTANT)
# -----------------------------
model = joblib.load("models/model.pkl")

st.set_page_config(page_title="Employee Performance Predictor", layout="centered")

st.title("👨‍💼 Employee Performance Predictor")

st.write("AI system to predict employee performance using ML")

# -----------------------------
# DATA
# -----------------------------
data = generate_data()

st.subheader("📊 Sample Dataset")
st.dataframe(data.head())

# -----------------------------
# INPUT
# -----------------------------
st.subheader("Enter Employee Details")

age = st.slider("Age", 20, 60, 30)
exp = st.slider("Experience", 0, 20, 5)
salary = st.slider("Salary", 20000, 150000, 50000)
training = st.slider("Training Hours", 0, 100, 20)
projects = st.slider("Projects Completed", 0, 15, 5)
satisfaction = st.slider("Satisfaction Level", 0.0, 1.0, 0.5)

input_data = np.array([[age, exp, salary, training, projects, satisfaction]])

# -----------------------------
# PREDICTION
# -----------------------------
if st.button("Predict Performance"):
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("🟢 High Performer")
    else:
        st.error("🔴 Low Performer")