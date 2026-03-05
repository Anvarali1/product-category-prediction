import streamlit as st
import joblib
import os
from src.predict import predict_category

st.title("🔮 Product Category Prediction")

model_path = "models/random_forest.pkl"

# Check if model exists
if os.path.exists(model_path):

    model = joblib.load(model_path)

    price = st.number_input("Price", 0.0)

    brand = st.number_input("Brand Code")

    event = st.number_input("Event Type Code")

    views = st.number_input("Session Views")

    if st.button("Predict"):

        pred, conf = predict_category(model, price, brand, event, views)

        st.success(f"Predicted Category: {pred}")

        st.write(f"Confidence Score: {conf:.2f}")

else:

    st.warning("⚠ Model not trained yet. Please train the model first from Model Training page.")