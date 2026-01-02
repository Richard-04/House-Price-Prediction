import streamlit as st
import pandas as pd
import joblib

# Load model and features
model = joblib.load("house_price_model.pkl")
features = joblib.load("model_features.pkl")

st.set_page_config(page_title="House Price Predictor", layout="centered")

st.title("🏠 House Price Prediction App")
st.write("Enter the house features below to predict the sale price💲.")

# Collect user input
st.subheader("House Features")

user_data = {}

for feature in features:
    label = feature.replace("_", " ")
    user_data[feature] = st.number_input(
        label,
        min_value=0.0,
        value=0.0
    )

# Predict button
if st.button("Predict House Price"):
    input_df = pd.DataFrame([user_data])
    prediction = model.predict(input_df)[0]

    st.success(f"💰 Estimated House Price: ${prediction:,.2f}")