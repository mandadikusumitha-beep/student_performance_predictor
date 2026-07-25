import pickle
import pandas as pd

# ==========================
# Load Trained Model
# ==========================
with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

print("=" * 50)
print("🎓 Student Performance Predictor")
print("=" * 50)

# ==========================
# Get User Input
# ==========================
study_hours = float(input("Enter Study Hours: "))
attendance = float(input("Enter Attendance (%): "))
previous_score = float(input("Enter Previous Exam Score: "))
assignments = int(input("Enter Number of Assignments Completed: "))

# ==========================
# Create DataFrame
# ==========================
input_data = pd.DataFrame({
    "Study_Hours": [study_hours],
    "Attendance": [attendance],
    "Previous_Score": [previous_score],
    "Assignments": [assignments]
})

# ==========================
# Predict
# ==========================
predicted_score = model.predict(input_data)[0]

# ==========================
# Display Result
# ==========================
print("\n" + "=" * 50)
print(f"📚 Predicted Final Score: {predicted_score:.2f}")

# Grade Prediction
if predicted_score >= 90:
    grade = "A+"
elif predicted_score >= 80:
    grade = "A"
elif predicted_score >= 70:
    grade = "B"
elif predicted_score >= 60:
    grade = "C"
elif predicted_score >= 50:
    grade = "D"
else:
    grade = "F"

print(f"🏆 Predicted Grade: {grade}")
print("=" * 50)