import streamlit as st
import pandas as pd

st.title("📈 Model Comparison")

data = {

    "Model":["Decision Tree","Random Forest","KNN"],

    "Accuracy":[0.78,0.85,0.80],

    "Macro F1":[0.75,0.83,0.77],

    "Top3 Accuracy":[0.90,0.95,0.92]

}

df = pd.DataFrame(data)

st.bar_chart(df.set_index("Model"))