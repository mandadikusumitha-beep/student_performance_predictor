# 🎓 Student Performance Predictor

A Machine Learning project that predicts a student's final exam score based on study habits and academic performance.

This project uses **Linear Regression** from Scikit-learn and provides both a **command-line interface** and a **Streamlit web application** for predictions.

---

## 📌 Features

- Predicts a student's final exam score
- Predicts the corresponding grade (A+, A, B, C, D, F)
- User-friendly Streamlit web application
- Command-line prediction script
- Model trained using Linear Regression
- Beginner-friendly and easy to understand

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle

---

## 📂 Project Structure

```
Student-Performance-Predictor/
│
├── student_data.csv
├── train_model.py
├── predict.py
├── app.py
├── requirements.txt
├── README.md
└── student_model.pkl
```

---

## 📊 Dataset

The dataset contains the following columns:

| Column | Description |
|----------|-------------|
| Study_Hours | Number of study hours per day |
| Attendance | Attendance percentage |
| Previous_Score | Previous exam marks |
| Assignments | Number of assignments completed |
| Final_Score | Final exam marks (Target Variable) |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Student-Performance-Predictor.git
```

### 2. Navigate to the project folder

```bash
cd Student-Performance-Predictor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Train the Model

Run:

```bash
python train_model.py
```

This will:

- Load the dataset
- Train the Linear Regression model
- Evaluate model performance
- Save the trained model as:

```
student_model.pkl
```

---

## 💻 Run the Prediction Script

```bash
python predict.py
```

Example:

```
Enter Study Hours: 6
Enter Attendance: 90
Enter Previous Score: 80
Enter Assignments: 9
```

Output:

```
Predicted Final Score: 87.45

Predicted Grade: A
```

---

## 🌐 Run the Streamlit Web App

```bash
streamlit run app.py
```

The application will open in your browser.

Features:

- Study Hours slider
- Attendance slider
- Previous Score slider
- Assignments slider
- Predict button
- Predicted Score
- Predicted Grade

---

## 📈 Machine Learning Algorithm

This project uses:

**Linear Regression**

Workflow:

1. Load dataset
2. Data preprocessing
3. Train-test split
4. Train Linear Regression model
5. Evaluate performance
6. Save trained model
7. Predict new student scores

---

## 📊 Evaluation Metrics

The model is evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

---

## 🎯 Future Improvements

- Add Random Forest Regressor
- Add XGBoost Regressor
- Improve dataset size
- Add feature importance visualization
- Deploy on Streamlit Community Cloud
- Store prediction history in a database
- Add student performance charts

---

## 📷 Screenshots

Add screenshots after running the application.

Example:

```
Home Page

Prediction Result

Performance Dashboard
```

---

## 👩‍💻 Author

**Your Name**

Student

Machine Learning Enthusiast

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ If you like this project

Please give this repository a ⭐ on GitHub.