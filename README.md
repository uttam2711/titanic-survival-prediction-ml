# 🚢 Titanic Survival Prediction — End-to-End Machine Learning Project

This project predicts whether a passenger would survive the Titanic disaster using a **Logistic Regression** model.  
The project covers everything from **data preprocessing → model training → evaluation → feature analysis → deployment using Streamlit**.

---

## 📌 Project Overview

The goal of this project is to understand the ML workflow by building a complete pipeline:

- 🧹 Data Cleaning  
- 🧭 Handling Missing Values  
- 🔤 Encoding Categorical Data  
- 🔀 Train–Test Split  
- 🤖 Training Logistic Regression  
- 📊 Model Evaluation  
- 📈 Feature Importance Visualization  
- 💾 Saving Model Using Joblib  
- 🌐 Building an Interactive Web App using Streamlit  

This is a beginner-friendly project.

---

## 📁 Project Structure
Titanic Survival Prediction/
│
├── data/
│ └── train.csv
├── src/
│ └── main.ipynb # EDA + preprocessing + model training + saving model
├── app.py # Streamlit web app
├── logistic_model.pkl # Saved ML model
└── README.md # Project documentation


---

## 🛠 Technologies Used

- Python  
- Pandas  
- NumPy  
- Scikit-Learn  
- Matplotlib  
- Streamlit  
- Joblib  

---

## 📊 Steps Performed

### **1️⃣ Load Dataset**
Read Titanic training data and inspect missing values.

### **2️⃣ Handle Missing Values**
- Fill missing `Age` using median  
- Fill missing `Fare` using median

### **3️⃣ Encode Categorical Columns**
Convert `Sex`:
- male → 0  
- female → 1  

### **4️⃣ Prepare Data for Training**
Separate features (X) and target (y).  
Perform train-test split with `test_size=0.2` and `random_state=42`.

### **5️⃣ Train Logistic Regression Model**
Fit the model on training data.

### **6️⃣ Model Evaluation**
Printed:
- Accuracy score  
- Classification report  

### **7️⃣ Feature Importance**
Visualized how each feature influences survival.

### **8️⃣ Save Model for Deployment**
Saved using:
```python
joblib.dump(model, "logistic_model.pkl")

9️⃣ Build Streamlit App

Users can enter:
Class
Sex
Age
Fare
SibSp
Parch
And the app predicts Survived / Not Survived.

streamlit run app.py

🖼 Example Output
Prediction UI (Streamlit)

Users enter passenger details and instantly see:

💚 Passenger WOULD HAVE SURVIVED
or

💀 Passenger WOULD NOT HAVE SURVIVED


🎯 Key Learnings

Data preprocessing fundamentals

Importance of handling missing values correctly

Encoding categorical variables

Basics of supervised ML with Logistic Regression

Understanding feature importance

Building ML apps with Streamlit

Saving/loading ML models for deployment


🔗 Connect With Me

If you found this project interesting, feel free to connect on LinkedIn!(Uttam Prajapat)
I am actively learning ML and building practical projects.