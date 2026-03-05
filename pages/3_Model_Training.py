import streamlit as st
import joblib
from src.preprocessing import load_data, encode_data
from src.train_model import train_models

st.title("⚙ Model Training")

if st.button("Train Models"):

    st.write("Loading data...")

    df = load_data()

    df = encode_data(df)

    st.write("Training models...")

    dt, rf, knn, X_test, y_test = train_models(df)

    # Save models
    joblib.dump(dt, "models/decision_tree.pkl")
    joblib.dump(rf, "models/random_forest.pkl")
    joblib.dump(knn, "models/knn.pkl")

    st.success("Models trained and saved successfully!")