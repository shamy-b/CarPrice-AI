# CarValuate Pro - Enterprise Car Price Prediction

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Accuracy](https://img.shields.io/badge/Model%20Accuracy-92%25-brightgreen.svg)](#model-details)

A machine learning-powered car price prediction system with an interactive Streamlit dashboard for enterprise market analytics.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Project Structure](#project-structure)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Model Details](#model-details)
7. [Input Parameters](#input-parameters)
8. [Output Metrics](#output-metrics)
9. [Tech Stack](#tech-stack)
10. [Screenshots](#screenshots)

---

## Project Overview

**CarValuate Pro** is an enterprise-grade car price prediction application that leverages machine learning to estimate used car market valuations. The system uses Random Forest regression trained on historical used car data to provide accurate price predictions with supporting analytics.

---

## Features

| Feature | Description |
|---------|-------------|
| **Real-time Prediction** | Instant car valuation based on user inputs |
| **Interactive Dashboard** | Enterprise-style analytics with charts and metrics |
| **Multi-Brand Support** | 20+ car manufacturers supported |
| **Model Comparison** | Visual comparison of Linear, Bagging, and Random Forest models |
| **Market Analytics** | Demand scores, variance indicators, and depreciation forecasts |
| **5-Year Forecast** | Projected value residual analysis |

---

## Project Structure

```
Car_Price/
├── app.py                         # Main Streamlit application
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── .gitignore                     # Git ignore rules
│
├── used_cars_data.csv             # Training dataset
├── Car_Price_Prediction.ipynb     # Model development notebook
│
├── random_forest_model.pkl        # Best performing model (92% accuracy)
├── bagging_regressor_model.pkl    # Secondary model (91% accuracy)
├── linear_regression_model.pkl    # Baseline model (65% accuracy)
│
└── .gradio/                       # Gradio deployment files
    └── certificate.pem            # SSL certificate
```

---

## Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Car_Price
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Usage

### Run the Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Using the Application

1. **Configure Asset** (Left Sidebar)
   - Select Manufacturer
   - Set Model Year (2000-2026)
   - Enter Odometer reading (KM)
   - Choose Transmission type
   - Select Fuel System
   - Input Mileage, Engine, Power, Seats

2. **Generate Valuation**
   - Click "Generate Valuation" button
   - View predicted price and analytics

---

## Model Details

### Performance Comparison

| Model | Accuracy (R² Score) | Status |
|-------|---------------------|--------|
| Linear Regression | 0.65 | Baseline |
| Bagging Regressor | 0.91 | Good |
| **Random Forest** | **0.92** | **Best** |

### Algorithm Details

- **Algorithm**: Random Forest Regressor
- **Estimators**: 100 trees (default)
- **Features Used**: 39 features (numeric + one-hot encoded)
- **Training Data**: 7,854 used car records

### Feature Engineering

| Feature Type | Features |
|--------------|----------|
| **Numeric** | Year, Kilometers Driven, Owner Type, Mileage, Engine, Power, Seats |
| **Brand (One-Hot)** | Audi, BMW, Bentley, Chevrolet, Datsun, Fiat, Force, Ford, Honda, Hyundai, ISUZU, Isuzu, Jaguar, Jeep, Land, Mahindra, Maruti, Mercedes-Benz, Mini, Mitsubishi, Nissan, Porsche, Renault, Skoda, Tata, Toyota, Volkswagen, Volvo |
| **Transmission** | Manual (binary) |
| **Fuel Type** | Diesel, LPG, Petrol (binary) |

---

## Input Parameters

| Parameter | Type | Range | Default |
|-----------|------|-------|---------|
| Manufacturer | Dropdown | 20 brands | Maruti |
| Model Year | Slider | 2000 - 2026 | 2019 |
| Odometer (KM) | Number | 0 - 1,000,000 | 45,000 |
| Transmission | Radio | Manual / Automatic | Manual |
| Fuel System | Radio | Petrol / Diesel / LPG | Petrol |
| Mileage (kmpl) | Number | 0.0 - 50.0 | 18.5 |
| Engine (CC) | Number | 500 - 5000 | 1248 |
| Power (bhp) | Number | 0 - 1000 | 88 |
| Seats | Dropdown | 2, 4, 5, 7, 8 | 5 |

---

## Output Metrics

| Metric | Description |
|--------|-------------|
| **Market Valuation** | Predicted price in Lakhs (₹) |
| **Market Variance** | Price volatility indicator (±%) |
| **Demand Score** | Market demand rating (Low/Medium/High) |
| **Model R²** | Prediction accuracy score |
| **Est. Depr.** | Estimated depreciation rate |

---

## Data Details

### Dataset Information

| Attribute | Value |
|-----------|-------|
| **Source** | Indian Used Car Market |
| **Records** | 7,854 cars |
| **Features** | 13 original columns |

### Data Columns

| Column | Type | Description |
|--------|------|-------------|
| Name | String | Car manufacturer and model |
| Year | Integer | Manufacturing year (2000-2020) |
| Location | String | City where car is listed |
| Kilometers_Driven | Integer | Total distance driven |
| Fuel_Type | Categorical | Petrol, Diesel, CNG, LPG |
| Transmission | Categorical | Manual, Automatic |
| Owner_Type | Categorical | First, Second, Third, Fourth+ |
| Mileage | Float | Fuel efficiency (kmpl) |
| Engine | Integer | Engine capacity (CC) |
| Power | Float | Brake horsepower (bhp) |
| Seats | Integer | Number of seats |
| New_Price | Float | Original showroom price (Lakhs) |
| Price | Float | **Target variable** - Resale price (Lakhs) |

### Data Preprocessing

1. **Missing Value Handling**: Imputed with median (numeric) and mode (categorical)
2. **Feature Extraction**: Extracted brand name from car Name
3. **One-Hot Encoding**: Applied to Brand, Transmission, and Fuel_Type
4. **Outlier Removal**: Trimmed extreme values in Kilometers_Driven and Price
5. **Feature Scaling**: StandardScaler applied to numeric features

---

## Tech Stack

| Category | Technology |
|----------|------------|
| **Frontend** | Streamlit |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn |
| **Visualization** | Plotly |
| **Model Serialization** | Joblib |
| **Deployment** | Gradio (optional) |

---

## Screenshots

### Main Dashboard
```
┌─────────────────────────────────────────────────────────────┐
│ Market Intelligence Hub                                     │
├─────────────────────────────────────────────────────────────┤
│ ┌──────────────────┐  ┌─────────────────────────────────┐   │
│ │  Market          │  │  Market Valuation              │   │
│ │  Valuation       │  │  ₹ 8.50 Lakh                   │   │
│ │                  │  │  Maruti 2019                   │   │
│ └──────────────────┘  └─────────────────────────────────┘   │
│                                                              │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │Variance  │ │Demand    │ │Model R²  │ │Depr.     │       │
│  │± 8.0%    │ │High      │ │0.92      │ │-6.1%     │       │
│  │Stable    │ │+14.2%    │ │RF Engine │ │          │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
└─────────────────────────────────────────────────────────────┘
```

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| **Model file not found** | Ensure `.pkl` files are in the same directory as `app.py` |
| **ImportError for Plotly** | Run `pip install plotly` |
| **Streamlit not found** | Run `pip install streamlit` |
| **Port already in use** | Run `streamlit run app.py --server.port 8502` |
| **Model prediction returns NaN** | Check all input values are within valid ranges |

### Performance Tips

- For better accuracy, use realistic values within the training data ranges
- Year should be between 2000-2020 for best predictions
- Extremely high kilometers driven may produce unrealistic prices

---

## License

MIT License - Internal Use Only

---

## Version

**CarValuate Pro v4.4**  
Proprietary Market Algorithm 2026