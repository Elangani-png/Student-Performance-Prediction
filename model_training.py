
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

# Locate project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load dataset
data = pd.read_csv(BASE_DIR / "dataset" / "student_data.csv")

# Create Pass/Fail target
data["result"] = (data["final_marks"] >= 50).astype(int)

# Select input features
X = data[
    ["study_hours", "attendance", "previous_marks",
     "assignments_completed"]
]

# Select target
y = data["result"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Create Machine Learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict test results
predictions = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("STUDENT PERFORMANCE PREDICTION")
print("--------------------------------")
print("Model: Random Forest Classifier")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test, predictions,
    target_names=["Fail", "Pass"],
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
model_dir = BASE_DIR / "models"
model_dir.mkdir(exist_ok=True)

joblib.dump(model, model_dir / "student_model.pkl")

print("\nModel saved successfully!")
