import streamlit as st
import pandas as pd
import numpy as np
from src.model import train_model
from src.data_generation import generate_data
from src.preprocess import split_data

st.set_page_config(page_title="Employee Performance Predictor", layout="centered")

st.title("👨‍💼 Employee Performance Predictor")
st.write("Predict whether an employee is a High Performer or Low Performer using AI.")

# -----------------------------
# Load or Generate Data
# -----------------------------
data = generate_data()

st.subheader("📊 Dataset Preview")
st.dataframe(data.head())

# -----------------------------
# Train Model
# -----------------------------
X_train, X_test, y_train, y_test = split_data(data)
model = train_model(X_train, y_train)

# -----------------------------
# User Input Section
# -----------------------------
st.subheader("🔍 Enter Employee Details")

age = st.slider("Age", 20, 60, 30)
exp = st.slider("Experience (years)", 0, 20, 5)
salary = st.slider("Salary", 20000, 150000, 50000)
training = st.slider("Training Hours", 0, 100, 20)
projects = st.slider("Projects Completed", 0, 15, 5)
satisfaction = st.slider("Satisfaction Level", 0.0, 1.0, 0.5)

input_data = np.array([[age, exp, salary, training, projects, satisfaction]])

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Performance"):
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    if prediction == 1:
        st.success("🟢 High Performer Employee")
    else:
        st.error("🔴 Low Performer Employee")

    st.write("📈 Prediction Probability:", probability)