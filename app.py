

import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load trained model
model_path = BASE_DIR / "models" / "student_model.pkl"
model = joblib.load(model_path)

# Sidebar
st.sidebar.title("🎓 Student Analytics")
st.sidebar.write("Machine Learning Project")

st.sidebar.divider()

st.sidebar.subheader("About Project")
st.sidebar.write(
    "This application predicts student academic "
    "performance using Machine Learning."
)

st.sidebar.subheader("Input Features")
st.sidebar.write("• Daily Study Hours")
st.sidebar.write("• Attendance Percentage")
st.sidebar.write("• Previous Exam Marks")
st.sidebar.write("• Assignments Completed")

st.sidebar.divider()
st.sidebar.caption("Developed using Python and Streamlit")

# Main dashboard
st.title("🎓 Student Performance Prediction")
st.write(
    "Analyze and predict student academic performance "
    "using Machine Learning."
)

st.divider()

# Student input section
st.subheader("📝 Enter Student Details")

with st.form("student_form"):

    col1, col2 = st.columns(2)

    with col1:
        study_hours = st.number_input(
            "Daily Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=4.0
        )

        attendance = st.slider(
            "Attendance Percentage",
            min_value=0,
            max_value=100,
            value=75
        )

    with col2:
        previous_marks = st.number_input(
            "Previous Exam Marks",
            min_value=0,
            max_value=100,
            value=60
        )

        assignments = st.number_input(
            "Assignments Completed",
            min_value=0,
            max_value=10,
            value=7
        )

    submit = st.form_submit_button(
        "🔍 Predict Student Performance",
        use_container_width=True
    )

# Prediction
if submit:

    input_data = pd.DataFrame(
        [[study_hours, attendance,
          previous_marks, assignments]],
        columns=[
            "study_hours",
            "attendance",
            "previous_marks",
            "assignments_completed"
        ]
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    classes = list(model.classes_)
    pass_index = classes.index(1)
    fail_index = classes.index(0)

    pass_probability = probabilities[pass_index] * 100
    fail_probability = probabilities[fail_index] * 100

    st.divider()
    st.subheader("📊 Prediction Results")

    result_col1, result_col2 = st.columns(2)

    with result_col1:
        st.metric(
            "Pass Probability",
            f"{pass_probability:.2f}%"
        )

    with result_col2:
        st.metric(
            "Fail Probability",
            f"{fail_probability:.2f}%"
        )

    if prediction == 1:
        st.success("🎉 Student is predicted to PASS!")
    else:
        st.error("Student is predicted to FAIL.")

    # Probability chart
    st.subheader("Performance Probability")

    chart_data = pd.DataFrame({
        "Result": ["Pass", "Fail"],
        "Probability": [
            pass_probability,
            fail_probability
        ]
    })

    st.bar_chart(
        chart_data,
        x="Result",
        y="Probability"
    )

    # Display input summary
    st.subheader("Student Input Summary")
    st.dataframe(input_data, use_container_width=True)

    st.caption(
        "Note: This prediction is for educational "
        "demonstration only. It is based on a small "
        "sample dataset and should not be treated "
        "as a reliable assessment of actual students."
    )
