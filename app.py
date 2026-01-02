import streamlit as st
import pandas as pd
import joblib

# Load model and features
model = joblib.load("house_price_model.pkl")
features = joblib.load("model_features.pkl")

st.set_page_config(page_title="🏠 House Price Predictor", layout="centered")

st.title("🏠 House Price Prediction App")
st.markdown("Enter the house features below to predict the sale price 💲.")

# --- USER INPUT ---
st.subheader("House Features")

user_data = {}

# Organize numeric inputs into 2 columns
col1, col2 = st.columns(2)

for feature in features:
    label = feature.replace("_", " ")

    # Sliders for common numeric features
    if feature in ["OverallQual", "OverallCond"]:
        user_data[feature] = col1.slider(label, 1, 10, 5)
    elif feature in ["GrLivArea", "TotalBsmtSF", "1stFlrSF", "GarageArea", "MasVnrArea", "LotFrontage", "LotArea"]:
        user_data[feature] = col2.slider(label, 0, 5000, 1000)
    elif feature in ["GarageCars"]:
        user_data[feature] = col1.slider(label, 0, 5, 1)
    elif feature in ["YearBuilt", "YearRemodAdd"]:
        user_data[feature] = col2.slider(label, 1800, 2025, 2000)
    else:
        user_data[feature] = col1.number_input(label, min_value=0.0, value=0.0)

# --- PREDICTION ---
if st.button("Predict House Price 💰"):
    input_df = pd.DataFrame([user_data])
    prediction = model.predict(input_df)[0]
    st.success(f"💰 Estimated House Price: ${prediction:,.2f}")