import streamlit as st
import joblib
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="E-Commerce Return Prediction",
    page_icon="🛒",
    layout="centered"
)
# Load the trained model
model = joblib.load("ecommerce_return_prediction_model.pkl")

# Title
st.title("🛒 E-Commerce Return Prediction System")

# Description
st.write("""
This application predicts whether a customer is likely to return a purchased product
using a trained Random Forest Machine Learning model.
""")

st.divider()

st.subheader("Enter Customer Details")
# Customer Age
customer_age = st.number_input(
    "Customer Age",
    min_value=18,
    max_value=70,
    value=30
)

# Customer Gender
customer_gender = st.selectbox(
    "Customer Gender",
    ["Female", "Male", "Other"]
)

# Product Category
product_category = st.selectbox(
    "Product Category",
    [
        "Beauty",
        "Electronics",
        "Fashion",
        "Groceries",
        "Home & Living",
        "Sports"
    ]
)

# Payment Method
payment_method = st.selectbox(
    "Payment Method",
    [
        "Cash on Delivery",
        "Credit Card",
        "Debit Card",
        "UPI",
        "Wallet"
    ]
)

# Order Value
order_value_usd = st.number_input(
    "Order Value (USD)",
    min_value=0.0,
    value=500.0
)

# Delivery Time
delivery_time_days = st.slider(
    "Delivery Time (Days)",
    min_value=1,
    max_value=14,
    value=7
)

# Customer Rating
customer_rating = st.slider(
    "Customer Rating",
    min_value=1.0,
    max_value=5.0,
    value=3.0,
    step=0.1
)

st.divider()

predict = st.button("🔮 Predict Return")
if predict:

    # Encode categorical values
    gender_map = {
        "Female": 0,
        "Male": 1,
        "Other": 2
    }

    product_map = {
        "Beauty": 0,
        "Electronics": 1,
        "Fashion": 2,
        "Groceries": 3,
        "Home & Living": 4,
        "Sports": 5
    }

    payment_map = {
        "Cash on Delivery": 0,
        "Credit Card": 1,
        "Debit Card": 2,
        "UPI": 3,
        "Wallet": 4
    }

    # Create input DataFrame
    input_data = pd.DataFrame({
        "customer_age": [customer_age],
        "customer_gender": [gender_map[customer_gender]],
        "product_category": [product_map[product_category]],
        "payment_method": [payment_map[payment_method]],
        "order_value_usd": [order_value_usd],
        "delivery_time_days": [delivery_time_days],
        "customer_rating": [customer_rating]
    })

    # Make prediction
    prediction = model.predict(input_data)

    st.divider()

    if prediction[0] == 1:
        st.error("🔴 Prediction: Product is likely to be Returned.")
    else:
        st.success("🟢 Prediction: Product is Not Likely to be Returned.")