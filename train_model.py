import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==========================
# Load Dataset
# ==========================
data = pd.read_csv("student_data.csv")

print("First 5 Rows of Dataset:")
print(data.head())

# ==========================
# Features (X) and Target (y)
# ==========================
X = data[["Study_Hours", "Attendance", "Previous_Score", "Assignments"]]
y = data["Final_Score"]

# ==========================
# Split Dataset
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# Train Model
# ==========================
model = LinearRegression()
model.fit(X_train, y_train)

# ==========================
# Make Predictions
# ==========================
y_pred = model.predict(X_test)

# ==========================
# Evaluate Model
# ==========================
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n========== MODEL PERFORMANCE ==========")
print(f"Mean Absolute Error : {mae:.2f}")
print(f"Mean Squared Error  : {mse:.2f}")
print(f"R2 Score            : {r2:.2f}")

# ==========================
# Save Model
# ==========================
with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel trained successfully!")
print("Saved as: student_model.pkl")