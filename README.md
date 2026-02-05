# Sales & Demand Forecasting System

A comprehensive machine learning system for predicting future sales using historical business data from the Superstore dataset (2014-2017).

## 🎯 Project Overview

This project implements an end-to-end sales forecasting solution that helps businesses:
- **Plan inventory** based on predicted demand
- **Manage cash flow** with accurate revenue forecasts
- **Optimize staffing** for seasonal variations
- **Avoid overstocking** and minimize losses

**Best Model Performance:** 17.14% MAPE (Mean Absolute Percentage Error)

## 📊 Dataset

- **Source:** Superstore Sales Dataset
- **Period:** January 2014 - December 2017
- **Records:** 9,994 orders
- **Total Sales:** $2.3M
- **Categories:** Furniture, Office Supplies, Technology

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Run Complete Pipeline

```bash
# Run all steps (data prep, EDA, feature engineering, modeling, visualization)
python main.py
```

### Run Individual Steps

```bash
# 1. Data preparation
python data_preparation.py

# 2. Exploratory data analysis
python eda_analysis.py

# 3. Feature engineering
python feature_engineering.py

# 4. Train models
python models/baseline_model.py
python models/regression_model.py
python models/timeseries_model.py

# 5. Evaluate models
python model_evaluation.py

# 6. Create visualizations
python create_visualizations.py
```

### Run Graphical Analysis Notebook

To view the **Graph Networks, Decision Trees, and Interactive Plots**:

```bash
jupyter notebook Data_Graphical_Representation.ipynb
```

## 📁 Project Structure

```
project/
├── data/                          # Processed datasets
│   ├── daily_sales.csv
│   ├── weekly_sales.csv
│   ├── monthly_sales.csv
│   ├── train_data.csv
│   ├── test_data.csv
│   └── features_*.csv
├── models/                        # Model implementations
│   ├── baseline_model.py
│   ├── regression_model.py
│   └── timeseries_model.py
├── results/                       # Model outputs
│   ├── model_comparison.csv
│   ├── future_forecast.csv
│   └── best_regression_model.pkl
├── visualizations/                # Charts and plots
│   ├── forecast_dashboard.png
│   ├── actual_vs_predicted.png
│   ├── future_forecast.png
│   └── ...
├── data_preparation.py            # Data cleaning
├── eda_analysis.py                # Exploratory analysis
├── feature_engineering.py         # Feature creation
├── model_evaluation.py            # Model comparison
├── create_visualizations.py       # Visualization generation
├── main.py                        # Main pipeline
├── business_report.md             # Executive summary
└── README.md                      # This file
```

## 🤖 Models Implemented

### Baseline Models
- Naive Forecast
- Moving Average (3-month, 6-month)
- Seasonal Naive

### Machine Learning Models
- Linear Regression
- Random Forest
- XGBoost

### Time Series Models
- ARIMA
- SARIMA (Seasonal ARIMA)
- **Prophet** ⭐ (Best Model)

## 📈 Results

| Model | MAPE | MAE | RMSE | R² |
|-------|------|-----|------|-----|
| **Prophet** | **17.14%** | **$12,024** | **$15,639** | **0.5692** |
| SARIMA | 17.63% | $11,713 | $13,996 | 0.6550 |
| XGBoost | 19.40% | $13,738 | $18,649 | 0.3874 |
| Random Forest | 19.61% | $14,269 | $20,175 | 0.2831 |

## 🔍 Key Findings

### Sales Growth
- **51.41% growth** from 2014 to 2017
- Average monthly sales: $47,858

### Seasonality
- **Best month:** November ($88,115 avg)
- **Worst month:** February ($14,938 avg)
- Strong Q4 performance (holiday season)

### Category Performance
- Technology: 36.4% of sales
- Furniture: 32.3% of sales
- Office Supplies: 31.3% of sales

## 💼 Business Recommendations

1. **Inventory Management**
   - Increase inventory 40-50% in Sep-Oct for holiday season
   - Reduce inventory in Jan-Feb during slow months

2. **Cash Flow Planning**
   - Expect 35-40% of annual revenue in Q4
   - Build cash reserves for Q1 operational costs

3. **Staffing**
   - Hire 20-30% additional staff Aug-Dec
   - Return to baseline in January

4. **Marketing**
   - Focus on Technology products in November
   - Run recovery campaigns in February

## 📊 Visualizations

All visualizations are in the `visualizations/` folder:

- `forecast_dashboard.png` - Main forecast with confidence intervals
- `actual_vs_predicted.png` - Model validation
- `future_forecast.png` - 12-month predictions
- `sales_trends.png` - Historical analysis
- `seasonality_analysis.png` - Seasonal patterns
- `category_breakdown.png` - Category performance
- `model_comparison.png` - Model metrics

## 🔧 Technical Details

### Feature Engineering
- **34 features** created including:
  - Time-based: Year, Month, Quarter, Week
  - Lag features: Previous 1, 2, 3, 6, 12 months
  - Rolling statistics: 3, 6, 12-month windows
  - Growth metrics: MoM, YoY growth rates

### Model Training
- **Train/Test Split:** 80/20 (time-based)
- **Training Period:** Jan 2014 - Feb 2017 (38 months)
- **Test Period:** Mar 2017 - Dec 2017 (10 months)
- **Validation:** Cross-validation with time series split

### Evaluation Metrics
- **MAPE:** Mean Absolute Percentage Error
- **MAE:** Mean Absolute Error (in dollars)
- **RMSE:** Root Mean Squared Error
- **R²:** Coefficient of Determination

## 📚 Dependencies

- pandas >= 2.0.0
- numpy >= 1.24.0
- matplotlib >= 3.7.0
- seaborn >= 0.12.0
- scikit-learn >= 1.3.0
- statsmodels >= 0.14.0
- prophet >= 1.1.0
- xgboost >= 1.7.0

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Time-series data preparation and cleaning
- ✅ Exploratory data analysis for business insights
- ✅ Feature engineering for forecasting
- ✅ Multiple forecasting techniques (ML + Time Series)
- ✅ Model evaluation and comparison
- ✅ Business-friendly visualization and reporting

## 📖 Documentation

- **Business Report:** `business_report.md` - Executive summary with actionable insights
- **Implementation Plan:** See planning documents for technical details

## 🔮 Future Enhancements

- Regional-level forecasting
- Category-specific models
- Customer segment analysis
- Real-time forecast updates
- Interactive dashboard (Streamlit/Dash)
- What-if scenario modeling

## 📝 License

This project is for educational and demonstration purposes.

## 👤 Author

Created as part of a Machine Learning sales forecasting task.

---

**For business insights and recommendations, see:** `business_report.md`
