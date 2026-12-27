
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load student dataset
data = pd.read_csv("dataset/student_data.csv")

# Create output folder for graphs
Path("outputs").mkdir(exist_ok=True)

# Chart 1: Student marks
plt.figure(figsize=(10, 5))
plt.bar(data["student_id"], data["final_marks"])
plt.title("Student Final Marks")
plt.xlabel("Student ID")
plt.ylabel("Final Marks")
plt.savefig("outputs/student_marks.png")
plt.show()

# Chart 2: Study hours vs final marks
plt.figure(figsize=(8, 5))
sns.scatterplot(
    x="study_hours",
    y="final_marks",
    data=data
)
plt.title("Study Hours vs Final Marks")
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.savefig("outputs/study_hours_analysis.png")
plt.show()

# Chart 3: Distribution of marks
plt.figure(figsize=(8, 5))
plt.hist(data["final_marks"], bins=5)
plt.title("Distribution of Student Marks")
plt.xlabel("Final Marks")
plt.ylabel("Number of Students")
plt.savefig("outputs/marks_distribution.png")
plt.show()

print("All graphs created successfully!")
