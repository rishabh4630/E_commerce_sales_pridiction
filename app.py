import streamlit as st
import pandas as pd
import joblib

# Load model and scaler
model = joblib.load("profit_prediction_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("ShopKart Profit Prediction")

# User Inputs
customer_age = st.number_input("Customer Age", min_value=18, max_value=80, value=25)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

city = st.selectbox(
    "City",
    [
        "Bengaluru",
        "Lucknow",
        "Jaipur",
        "Pune",
        "Delhi",
        "Chennai",
        "Hyderabad",
        "Mumbai"
    ]
)

category = st.selectbox(
    "Category",
    [
        "Beauty",
        "Electronics",
        "Fashion",
        "Furniture",
        "Grocery",
        "Sports"
    ]
)

qty = st.number_input("Quantity", min_value=1, value=1)

unit_price = st.number_input("Unit Price", min_value=0.0, value=500.0)

discount = st.number_input("Discount (%)", min_value=0.0, value=5.0)

shipping = st.number_input("Shipping Cost", min_value=0.0, value=50.0)

delivery = st.number_input("Delivery Days", min_value=1, value=3)

sales = st.number_input("Sales", min_value=0.0, value=1000.0)

profit = st.number_input("Profit", value=200.0)

rating = st.slider("Rating", 1.0, 5.0, 4.0)

month = st.selectbox("Month", list(range(1, 13)))

year = st.selectbox("Year", [2023, 2024, 2025])

day = st.selectbox(
    "Day of Week",
    [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
)

# Feature Engineering
weekend = 1 if day in ["Saturday", "Sunday"] else 0

profit_margin = (profit / sales) * 100 if sales > 0 else 0

revenue_per_item = sales / qty if qty > 0 else 0

if st.button("Predict"):

    data = pd.DataFrame({
        "Customer_Age": [customer_age],
        "Qty": [qty],
        "Unit Price": [unit_price],
        "Discount": [discount],
        "Shipping": [shipping],
        "Delivery": [delivery],
        "Sales": [sales],
        "Profit": [profit],
        "Rating": [rating],
        "Month": [month],
        "Year": [year],
        "Weekend": [weekend],
        "Profit_Margin": [profit_margin],
        "Revenue_per_Item": [revenue_per_item],
        "Gender": [gender],
        "City": [city],
        "Category": [category],
        "Day_of_Week": [day]
    })

    # Apply One-Hot Encoding
    data = pd.get_dummies(data)

    # Match columns used during training
    data = data.reindex(columns=model.feature_names_in_, fill_value=0)

    # Scale input
    data = scaler.transform(data)

    # Prediction
    prediction = model.predict(data)[0]

    if prediction == 1:
        st.success("Predicted Profit Category: High Profit")
    else:
        st.error("Predicted Profit Category: Low Profit")
