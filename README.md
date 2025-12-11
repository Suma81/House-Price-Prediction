# 🏠 House Price Prediction App

A machine learning-powered web application built with Streamlit that predicts house prices in India based on various property features.

## 📋 Features

- **Interactive Price Prediction**: Input property details and get instant price estimates
- **Price per Square Foot Analysis**: Understand the value per unit area
- **Visual Insights**: Compare your property with market data through interactive charts
- **User-Friendly Interface**: Clean and intuitive design for easy navigation


## 🛠️ Technologies Used

- **Python 3.8+**
- **Streamlit**: Web application framework
- **Scikit-learn**: Machine learning model
- **Pandas**: Data manipulation
- **NumPy**: Numerical computations
- **Matplotlib & Seaborn**: Data visualization
- **Joblib**: Model serialization

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager


## 📂 Project Structure

```
house-price-prediction/
│
├── app.py                      # Main Streamlit application
├── model.pkl                   # Trained ML model
├── House Price India.csv       # Dataset
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore file
└── LICENSE                     # License file
```

## 🎯 Usage

1. **Enter Property Details**:
   - Number of bedrooms
   - Number of bathrooms
   - Living area (in square feet)
   - Property condition (1-5 scale)
   - Number of nearby schools

2. **Click "Predict Price"**: Get instant price estimation

3. **View Insights**: Analyze how your property compares with market data

## 📊 Model Information

The application uses a machine learning model trained on Indian house price data. The model considers the following features:

- Bedrooms
- Bathrooms
- Living Area (sq ft)
- Condition (1-5 rating)
- Number of Schools Nearby
