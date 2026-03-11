import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.title("Smart Agriculture Data Platform")

st.header("Crop Recommendation Test")

N = st.number_input("Nitrogen")
P = st.number_input("Phosphorus")
K = st.number_input("Potassium")

temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")

ph = st.number_input("pH")
rainfall = st.number_input("Rainfall")

if st.button("Predict Crop"):

    data = {
        "N": N,
        "P": P,
        "K": K,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }

    response = requests.post(
        "http://127.0.0.1:8000/recommend-crop",
        json=data
    )

    result = response.json()

    st.success(f"Recommended Crop: {result['recommended_crop']}")

st.header("Dataset Visualization")

df = pd.read_csv("data/Crop_recommendation.csv")

st.subheader("Dataset Preview")
st.write(df.head())

st.subheader("Crop Distribution")

fig1 = px.histogram(df, x="label")

st.plotly_chart(fig1)

st.subheader("Rainfall vs Temperature")

fig2 = px.scatter(df, x="rainfall", y="temperature", color="label")

st.plotly_chart(fig2)

st.subheader("Soil Nutrient Comparison")

fig3 = px.scatter(df, x="N", y="P", size="K", color="label")

st.plotly_chart(fig3)