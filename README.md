

# 🎓 Student Performance Prediction

## 📌 Project Overview

Student Performance Prediction is a Machine Learning project that predicts whether a student will Pass or Fail based on academic and study-related information.

## 🎯 Objectives

- Analyze student academic performance.
- Predict student Pass or Fail status.
- Understand student study patterns.
- Display prediction results through a web application.

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib

## 📊 Input Features

1. Daily Study Hours
2. Attendance Percentage
3. Previous Exam Marks
4. Assignments Completed

## 🤖 Machine Learning Algorithm

Random Forest Classifier

## 📁 Project Structure

- app.py
- dataset/
- models/
- src/
- README.md

## ⚙️ How to Run the Project

### 1. Install required libraries

pip install streamlit pandas scikit-learn joblib matplotlib

### 2. Train the model

python src/model_training.py

### 3. Run the application

python -m streamlit run app.py

## 📈 Output

The application predicts student performance as Pass or Fail and displays the estimated prediction probabilities.

## ⚠️ Disclaimer

This project is developed for educational purposes using a sample dataset. Predictions should not be considered a reliable assessment of actual students.
