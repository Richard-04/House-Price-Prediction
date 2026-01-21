import streamlit as st
import pandas as pd
import numpy as np
import joblib

# -----------------------
# Load model, features, and optional scaler
# -----------------------
model = joblib.load("model/house_price_model.pkl")
features = joblib.load("model/model_features.pkl")

# If you used scaling during training, uncomment the next line
# scaler = joblib.load("model/scaler.pkl")

# -----------------------
# Page setup
# -----------------------
st.set_page_config(page_title="🏠 House Price Predictor", layout="centered")
st.title("🏠 House Price Prediction App")
st.markdown("Enter the house features below to predict the sale price 💲.")

# -----------------------
# Optional CSS styling for sliders
# -----------------------
st.markdown("""
<style>
div[data-baseweb="slider"] input {
    accent-color: purple;
}
div[data-baseweb="slider"] span {
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -----------------------
# Collect user input in two columns
# -----------------------
st.subheader("House Features")
user_data = {}
col1, col2 = st.columns(2)

for feature in features:
    label = feature.replace("_", " ").title()

    # Adjust slider ranges as appropriate
    if feature in ["OverallQual", "OverallCond"]:
        user_data[feature] = col1.slider(label, 1, 10, 5)
    elif feature in ["GrLivArea", "TotalBsmtSF", "1stFlrSF", "GarageArea", "MasVnrArea", "LotFrontage", "LotArea"]:
        user_data[feature] = col2.slider(label, 0, 5000, 1000)
    elif feature in ["GarageCars"]:
        user_data[feature] = col1.slider(label, 0, 5, 1)
    elif feature in ["YearBuilt", "YearRemodAdd"]:
        user_data[feature] = col2.slider(label, 1800, 2025, 2000)
    else:
        # For any other numeric input
        user_data[feature] = col1.number_input(label, min_value=0.0, value=0.0)

# -----------------------
# Predict button
# -----------------------
if st.button("Predict House Price 💰"):
    input_df = pd.DataFrame([user_data])
    # Ensure correct column order
    input_df = input_df[features]

    # Apply scaler if used
    # input_scaled = scaler.transform(input_df)
    # prediction = model.predict(input_scaled)[0]

    prediction = model.predict(input_df)[0]
<<<<<<< HEAD
=======

>>>>>>> edf0eea (New deployment)
    st.success(f"💰 Estimated House Price: ${prediction:,.2f}")
