
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load(
        "models/customer_churn_model.pkl"
    )

model = load_model()

# Application title
st.title("📊 Customer Churn Prediction")

st.write(
    "This application uses Machine Learning to predict "
    "whether a telecommunications customer is likely to leave or stay."
)

st.divider()

st.subheader("Enter Customer Information")

# Customer inputs
tenure = st.slider(
    "Customer Tenure (Months)",
    min_value=0,
    max_value=72,
    value=12
)

contract = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

monthly_charges = st.number_input(
    "Monthly Charges ($)",
    min_value=0.0,
    max_value=200.0,
    value=70.0,
    step=1.0
)

# Prediction
if st.button("Predict Customer Churn", type="primary"):

    customer_data = pd.DataFrame({
        "tenure": [tenure],
        "Contract": [contract],
        "MonthlyCharges": [monthly_charges]
    })

    prediction = model.predict(customer_data)[0]
    probabilities = model.predict_proba(customer_data)[0]

    classes = list(model.classes_)

    churn_probability = probabilities[classes.index(1)]
    stay_probability = probabilities[classes.index(0)]

    st.divider()
    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ Customer is likely to leave.")
    else:
        st.success("✅ Customer is likely to stay.")

    st.write(
        f"**Probability of Churning:** "
        f"{churn_probability * 100:.2f}%"
    )

    st.progress(float(churn_probability))

    st.write(
        f"**Probability of Staying:** "
        f"{stay_probability * 100:.2f}%"
    )

    st.write(
        f"**Prediction Confidence:** "
        f"{max(churn_probability, stay_probability) * 100:.2f}%"
    )

    if prediction == 1:
        st.info(
            "Business Recommendation: Consider contacting this "
            "customer and offering retention support."
        )
    else:
        st.info(
            "Business Recommendation: Continue providing good "
            "customer service to maintain customer satisfaction."
        )

st.divider()

st.caption(
    "Customer Churn Prediction | Supervised Learning | Logistic Regression"
)
