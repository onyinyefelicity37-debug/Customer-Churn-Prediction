
# Customer Churn Prediction

## Project Overview

Customer Churn Prediction is a supervised machine learning project that predicts whether a telecommunications customer is likely to leave or stay with a company.

The project uses the Telco Customer Churn dataset and Logistic Regression to classify customers based on selected customer information.

## Project Objectives

- Explore and understand customer churn data.
- Clean and prepare the dataset.
- Build a supervised machine learning model.
- Evaluate model performance.
- Develop a Streamlit application for customer churn prediction.

## Dataset

Telco Customer Churn dataset from Kaggle.

Dataset link:
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

## Machine Learning Algorithm

Logistic Regression.

## Model Features

- Customer Tenure
- Contract Type
- Monthly Charges

## Data Preprocessing

- Conversion of TotalCharges to numerical format.
- Handling missing values.
- StandardScaler for numerical features.
- OneHotEncoder for categorical features.

## Model Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## Application

The Streamlit application allows users to enter customer information and receive a prediction indicating whether the customer is likely to leave or stay.

## Project Structure

Customer_Churn_Prediction/
- Customer_Churn_Prediction_Final.ipynb
- app.py
- requirements.txt
- README.md
- data/
- models/
    - customer_churn_model.pkl

## How to Run the Application

Install the required libraries:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Conclusion

This project demonstrates how supervised machine learning can help telecommunications companies identify customers who may be at risk of leaving and support customer retention strategies.


🚀 Live Demo

Try the Customer Churn Prediction application here:

"Launch Customer Churn Prediction App" (https://customer-churn-prediction-bxcivwfuok23yunhkqthrb.streamlit.app/)

The interactive app allows users to enter customer tenure, contract type, and monthly charges to predict whether a telecommunications customer is likely to leave or stay. It also displays churn probability and a business recommendation.
