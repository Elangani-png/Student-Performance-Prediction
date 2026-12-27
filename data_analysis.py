
import pandas as pd

# Load student dataset
data = pd.read_csv("dataset/student_data.csv")

# Display first 5 student records
print("STUDENT DATA")
print(data.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(data.info())

# Calculate average marks
average_marks = data["final_marks"].mean()

print("\nAverage Final Marks:", average_marks)

# Find highest marks
highest_marks = data["final_marks"].max()

print("Highest Marks:", highest_marks)

# Find lowest marks
lowest_marks = data["final_marks"].min()

print("Lowest Marks:", lowest_marks)
