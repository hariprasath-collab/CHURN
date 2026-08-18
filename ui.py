import streamlit as st
import requests

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Churn Prediction")
st.write("Enter customer details to predict churn risk.")

st.divider()

# Customer inputs

gender = st.selectbox(
    "Gender",
    [0, 1],
    format_func=lambda x: "Male" if x == 0 else "Female"
)

senior_citizen = st.selectbox(
    "Senior Citizen",
    [0, 1],
    format_func=lambda x: "No" if x == 0 else "Yes"
)

tenure_months = st.number_input(
    "Tenure (Months)",
    min_value=0,
    max_value=72,
    value=12
)

contract_type = st.selectbox(
    "Contract Type",
    [0, 1, 2]
)

internet_service = st.selectbox(
    "Internet Service",
    [0, 1, 2]
)

payment_method = st.selectbox(
    "Payment Method",
    [0, 1, 2, 3]
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=70.0
)

total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=840.0
)

support_tickets = st.number_input(
    "Support Tickets",
    min_value=0,
    max_value=10,
    value=2
)

late_payments = st.number_input(
    "Late Payments",
    min_value=0,
    max_value=8,
    value=1
)

online_security = st.selectbox(
    "Online Security",
    [0, 1]
)

tech_support = st.selectbox(
    "Tech Support",
    [0, 1]
)

paperless_billing = st.selectbox(
    "Paperless Billing",
    [0, 1]
)

st.divider()

if st.button("🔮 Predict Churn", use_container_width=True):

    data = {
        "gender": gender,
        "senior_citizen": senior_citizen,
        "tenure_months": tenure_months,
        "contract_type": contract_type,
        "internet_service": internet_service,
        "payment_method": payment_method,
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "support_tickets": support_tickets,
        "late_payments": late_payments,
        "online_security": online_security,
        "tech_support": tech_support,
        "paperless_billing": paperless_billing
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=data
        )

        if response.status_code == 200:

            result = response.json()

            prediction = result["prediction"]
            probability = result["probability"]

            if prediction  < 0.5:
                st.error("⚠️ Customer is likely to CHURN")
            else:
                st.success("✅ Customer is likely to STAY")

            st.metric(
                "Churn Probability",
                f"{probability * 100:.2f}%"
            )

        else:
            st.error("FastAPI returned an error")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error(
            "❌ FastAPI is not running. "
            "Start FastAPI first."
        )