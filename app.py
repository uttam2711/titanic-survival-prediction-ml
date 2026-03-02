import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("logistic_model.pkl")

st.title("🚢 Titanic Survival Prediction App")
st.write("Enter passenger details to predict survival probability.")

# Form inputs
pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["male", "female"])
age = st.slider("Age", 0, 80, 25)
fare = st.slider("Fare", 0, 550, 30)
sibsp = st.number_input("Number of Siblings/Spouses Aboard", 0, 8, 0)
parch = st.number_input("Number of Parents/Children Aboard", 0, 6, 0)

# Convert sex
sex_encoded = 1 if sex == "female" else 0

# Prediction button
if st.button("Predict Survival"):
    data = np.array([[pclass, sex_encoded, age, fare, sibsp, parch]])
    prediction = model.predict(data)[0]
    
    if prediction == 1:
        st.success("💚 Prediction: Passenger WOULD HAVE SURVIVED")
    else:
        st.error("💀 Prediction: Passenger WOULD NOT HAVE SURVIVED")