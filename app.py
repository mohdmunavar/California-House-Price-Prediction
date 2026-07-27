import streamlit as st
import joblib
import numpy as np

# Load the trained model
model = joblib.load("house_model.pkl")

st.title("🏠 House Price Prediction")

st.write("Enter the house details below:")

area = st.number_input("Area (sq ft)", min_value=500, max_value=10000, value=1500)
bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=3)
bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)
stories = st.number_input("Stories", min_value=1, max_value=5, value=2)

if st.button("Predict Price"):
    features = np.array([[area, bedrooms, bathrooms, stories]])
    prediction = model.predict(features)

    st.success(f"Estimated House Price: ₹{prediction[0]:,.2f}")