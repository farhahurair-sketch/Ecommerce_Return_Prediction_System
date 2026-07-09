# E-Commerce Return Prediction System

## Project Overview
This project predicts whether a customer is likely to return a purchased product using Machine Learning.

## Dataset
- Source: Kaggle
- Records: 5000
- Features:
  - Customer Age
  - Customer Gender
  - Product Category
  - Payment Method
  - Order Value (USD)
  - Delivery Time (Days)
  - Customer Rating

## Machine Learning Model
- Algorithm: Random Forest Classifier
- Hyperparameter Tuning: GridSearchCV
- Final Accuracy: 49.5%

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

## How to Run the App

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Project Structure

```
Ecommerce_Return_Prediction_App/
│
├── app.py
├── ecommerce_return_prediction_model.pkl
├── requirements.txt
└── README.md
```

## Author

Fathima farha p