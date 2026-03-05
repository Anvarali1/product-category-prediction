import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📊 Exploratory Data Analysis")

df = pd.read_csv("data/processed/cleaned_data.csv")

st.subheader("Top Categories")

fig,ax = plt.subplots()

top_cat = df['category'].value_counts().head(10)

sns.barplot(x=top_cat.values,y=top_cat.index,ax=ax)

st.pyplot(fig)


st.subheader("Price Distribution")

fig,ax = plt.subplots()

sns.boxplot(x='category',y='price',data=df,ax=ax)

plt.xticks(rotation=90)

st.pyplot(fig)