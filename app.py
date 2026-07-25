import streamlit as st
import pickle
import pandas as pd

# ==========================
# Load Trained Model
# ==========================
@st.cache_resource
def load_model():
    with open("student_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# ==========================
# Page Configuration
# ==========================
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Predictor")
st.write("Predict a student's final exam score using Machine Learning.")

st.markdown("---")

# ==========================
# User Inputs
# ==========================
study_hours = st.slider(
    "Study Hours per Day",
    min_value=0.0,
    max_value=12.0,
    value=5.0,
    step=0.5
)

attendance = st.slider(
    "Attendance (%)",
    min_value=0,
    max_value=100,
    value=80
)

previous_score = st.slider(
    "Previous Exam Score",
    min_value=0,
    max_value=100,
    value=70
)

assignments = st.slider(
    "Assignments Completed",
    min_value=0,
    max_value=10,
    value=5
)

st.markdown("---")

# ==========================
# Prediction
# ==========================
if st.button("Predict Final Score"):

    input_data = pd.DataFrame({
        "Study_Hours": [study_hours],
        "Attendance": [attendance],
        "Previous_Score": [previous_score],
        "Assignments": [assignments]
    })

    prediction = model.predict(input_data)[0]
    prediction = max(0, min(100, prediction))

    if prediction >= 90:
        grade = "A+"
        emoji = "🏆"
    elif prediction >= 80:
        grade = "A"
        emoji = "🥇"
    elif prediction >= 70:
        grade = "B"
        emoji = "🥈"
    elif prediction >= 60:
        grade = "C"
        emoji = "🥉"
    elif prediction >= 50:
        grade = "D"
        emoji = "📘"
    else:
        grade = "F"
        emoji = "📕"

    st.success(f"Predicted Final Score: **{prediction:.2f}**")
    st.info(f"Predicted Grade: **{grade}** {emoji}")

    st.markdown("### Input Summary")
    st.table(pd.DataFrame({
        "Feature": [
            "Study Hours",
            "Attendance",
            "Previous Score",
            "Assignments"
        ],
        "Value": [
            study_hours,
            f"{attendance}%",
            previous_score,
            assignments
        ]
    }))

st.markdown("---")
st.caption("Built with ❤️ using Python, Scikit-learn, and Streamlit.")