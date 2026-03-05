import streamlit as st

st.set_page_config(
    page_title="Product Category Prediction",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Product Category Prediction Model")

st.write("""
Welcome to the Product Category Prediction System.

This application predicts the category of an e-commerce product
based on:

• Price  
• Brand  
• Event Type  
• Session View Count

Use the sidebar to navigate between pages.
""")