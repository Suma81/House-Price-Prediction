import streamlit as st
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="House Price Prediction", layout="wide")

model = joblib.load("model.pkl")

st.title("🏠 House Price Prediction App")
st.write("A machine learning powered app to estimate house prices and give insights.")
st.divider()

# -------------------------------
# INPUT SECTION
# -------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    bedrooms = st.number_input("Bedrooms", min_value=0, value=2)
    livingarea = st.number_input("Living Area (sq ft)", min_value=100, value=1200)

with col2:
    bathrooms = st.number_input("Bathrooms", min_value=0, value=2)
    condition = st.number_input("Condition (1–5)", min_value=1, max_value=5, value=3)

with col3:
    numberofschools = st.number_input("Schools Nearby", min_value=0, value=1)

st.divider()

x = [[bedrooms, bathrooms, livingarea, condition, numberofschools]]
predictbutton = st.button("🔮 Predict Price")

# -------------------------------
# PREDICTION SECTION
# -------------------------------
if predictbutton:

    x_array = np.array(x)
    prediction = model.predict(x_array)[0]
    price_per_sqft = prediction / livingarea

    st.success("🎉 Prediction Successful!")

    card1, card2 = st.columns(2)

    with card1:
        st.markdown(f"""
        <div style="padding:20px; border-radius:12px; background:#f1f5ff; border-left:6px solid #4f46e5;">
            <h3>Estimated Price</h3>
            <h2>₹{prediction:,.2f}</h2>
        </div>
        """, unsafe_allow_html=True)

    with card2:
        st.markdown(f"""
        <div style="padding:20px; border-radius:12px; background:#fff7ed; border-left:6px solid #f97316;">
            <h3>Price per Sqft</h3>
            <h2>₹{price_per_sqft:,.2f}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.header("📊 Insights")

    # Load dataset
    data = pd.read_csv("House Price India.csv")

    if "living area" in data.columns:
        data.rename(columns={"living area": "LivingArea"}, inplace=True)

    data["price_per_sqft"] = data["Price"] / data["LivingArea"]

    # GRAPHS SECTION
    g1, g2 = st.columns(2)

    with g1:
        st.subheader("Living Area vs Price")
        fig, ax = plt.subplots()
        ax.scatter(data["LivingArea"], data["Price"], alpha=0.4)
        ax.scatter(livingarea, prediction, color="red", s=200)
        ax.set_xlabel("Living Area (sq ft)")
        ax.set_ylabel("Price")
        st.pyplot(fig)

    with g2:
        st.subheader("Price Distribution")
        fig2, ax2 = plt.subplots()
        sns.histplot(data["Price"], bins=30, kde=True, ax=ax2)
        ax2.axvline(prediction, color="red", linestyle="--", linewidth=2)
        st.pyplot(fig2)

    st.divider()

else:
    st.info("Enter details and click Predict to continue.")
