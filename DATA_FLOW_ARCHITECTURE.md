# 📊 Sales Forecasting System - Data Flow & Architecture

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    RAW DATA INPUT                                │
│              Sample - Superstore.csv                             │
│                  (9,994 orders)                                  │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              DATA PREPARATION LAYER                              │
│         (data_preparation.py)                                    │
│                                                                   │
│  • Load CSV with proper encoding                                 │
│  • Parse dates (Order Date, Ship Date)                          │
│  • Sort chronologically                                          │
│  • Check data quality (no missing values found)                  │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              TIME AGGREGATION LAYER                              │
│                                                                   │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│  │   DAILY     │  │   WEEKLY    │  │   MONTHLY   │            │
│  │ 1,458 rows  │  │  209 rows   │  │   48 rows   │ ← PRIMARY  │
│  └─────────────┘  └─────────────┘  └─────────────┘            │
│                                                                   │
│  Aggregated Metrics: Sales, Quantity, Profit, Order_Count       │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              TRAIN/TEST SPLIT (Time-Based)                       │
│                                                                   │
│  ┌──────────────────────────┐  ┌──────────────────┐            │
│  │     TRAINING SET         │  │    TEST SET      │            │
│  │   Jan 2014 - Feb 2017    │  │ Mar - Dec 2017   │            │
│  │      38 months           │  │   10 months      │            │
│  │      (80%)               │  │    (20%)         │            │
│  └──────────────────────────┘  └──────────────────┘            │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              FEATURE ENGINEERING LAYER                           │
│         (feature_engineering.py)                                 │
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐                    │
│  │  TIME FEATURES   │  │  LAG FEATURES    │                    │
│  │  (13 features)   │  │  (5 features)    │                    │
│  │                  │  │                  │                    │
│  │ • Year           │  │ • lag_1          │                    │
│  │ • Month          │  │ • lag_2          │                    │
│  │ • Quarter        │  │ • lag_3          │                    │
│  │ • Week           │  │ • lag_6          │                    │
│  │ • Cyclical       │  │ • lag_12         │                    │
│  │ • Indicators     │  │                  │                    │
│  └──────────────────┘  └──────────────────┘                    │
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐                    │
│  │ ROLLING STATS    │  │ GROWTH METRICS   │                    │
│  │ (12 features)    │  │  (4 features)    │                    │
│  │                  │  │                  │                    │
│  │ • MA (3,6,12)    │  │ • MoM growth     │                    │
│  │ • Std (3,6,12)   │  │ • YoY growth     │                    │
│  │ • Min/Max        │  │ • Momentum_3     │                    │
│  │                  │  │ • Momentum_6     │                    │
│  └──────────────────┘  └──────────────────┘                    │
│                                                                   │
│              TOTAL: 34 ENGINEERED FEATURES                       │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              MODEL TRAINING LAYER                                │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   BASELINE   │  │  REGRESSION  │  │ TIME SERIES  │         │
│  │   MODELS     │  │   MODELS     │  │   MODELS     │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│         │                 │                  │                   │
│         ▼                 ▼                  ▼                   │
│  • Naive          • Random Forest    • ARIMA                    │
│  • Moving Avg     • XGBoost          • SARIMA                   │
│  • Seasonal       • Linear Reg       • Prophet ⭐               │
│                                                                   │
│              9 MODELS TRAINED & EVALUATED                        │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              MODEL EVALUATION LAYER                              │
│         (model_evaluation.py)                                    │
│                                                                   │
│  Metrics Calculated:                                             │
│  • MAPE (Mean Absolute Percentage Error)                        │
│  • MAE (Mean Absolute Error)                                    │
│  • RMSE (Root Mean Squared Error)                               │
│  • R² (Coefficient of Determination)                            │
│                                                                   │
│  ┌────────────────────────────────────────┐                     │
│  │      BEST MODEL SELECTION              │                     │
│  │                                        │                     │
│  │  Prophet: 17.14% MAPE ✅               │                     │
│  │  (Lowest error, best performance)      │                     │
│  └────────────────────────────────────────┘                     │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              VISUALIZATION & REPORTING LAYER                     │
│         (create_visualizations.py)                               │
│                                                                   │
│  Generated Outputs:                                              │
│  • Forecast Dashboard (historical + predictions)                │
│  • Actual vs Predicted (validation)                             │
│  • Future Forecast (12 months ahead)                            │
│  • Model Comparison Charts                                      │
│  • Seasonality Analysis                                         │
│  • Category Breakdown                                           │
│                                                                   │
│              8 PROFESSIONAL VISUALIZATIONS                       │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              BUSINESS INSIGHTS LAYER                             │
│         (business_report.md)                                     │
│                                                                   │
│  Deliverables:                                                   │
│  • Executive Summary                                             │
│  • Key Findings (Growth: 51.41%, Seasonality patterns)         │
│  • Actionable Recommendations                                   │
│    - Inventory planning (40-50% increase in Sep-Oct)           │
│    - Cash flow management (Q4 = 35-40% of revenue)             │
│    - Staffing strategy (20-30% increase Aug-Dec)               │
│    - Marketing timing (November peak focus)                     │
│  • Risk assessment & limitations                                │
│  • Implementation checklist                                     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📦 Data Storage & Assignment Flow

### 1. Raw Data → Processed Data

```python
# INPUT
Sample - Superstore.csv (2.3 MB)
├── 9,994 rows
├── 21 columns
└── Date range: 2014-01-03 to 2017-12-30

# PROCESSING
df = pd.read_csv('Sample - Superstore.csv', encoding='latin1')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df = df.sort_values('Order Date')

# OUTPUT → data/
├── daily_sales.csv      (1,458 rows)
├── weekly_sales.csv     (209 rows)
├── monthly_sales.csv    (48 rows)  ← Main dataset
├── train_data.csv       (38 rows)
└── test_data.csv        (10 rows)
```

### 2. Feature Engineering Pipeline

```python
# INPUT
monthly_sales.csv
├── Month (datetime)
├── Sales (float)
├── Quantity (int)
├── Profit (float)
└── Order_Count (int)

# TRANSFORMATION
def create_features(df):
    # Time features
    df['Year'] = df['Month'].dt.year
    df['Month_Num'] = df['Month'].dt.month
    df['Quarter'] = df['Month'].dt.quarter
    
    # Lag features
    df['lag_1'] = df['Sales'].shift(1)
    df['lag_12'] = df['Sales'].shift(12)
    
    # Rolling features
    df['rolling_mean_3'] = df['Sales'].rolling(3).mean()
    
    # Growth features
    df['mom_growth'] = df['Sales'].pct_change()
    
    return df

# OUTPUT → data/
├── features_train.csv   (38 rows × 39 columns)
├── features_test.csv    (10 rows × 39 columns)
└── features_all.csv     (48 rows × 39 columns)
```

### 3. Model Training & Storage

```python
# BASELINE MODELS (No features needed)
train['Sales'] → Simple aggregations → predictions

# ML MODELS (Use engineered features)
X_train = features_train[feature_cols]  # 34 features
y_train = features_train['Sales']

model.fit(X_train, y_train)
predictions = model.predict(X_test)

# TIME SERIES MODELS (Use time series format)
prophet_df = pd.DataFrame({
    'ds': train['Month'],  # Date column
    'y': train['Sales']    # Target column
})

# OUTPUT → results/
├── baseline_results.csv      (4 models)
├── regression_results.csv    (3 models)
├── timeseries_results.csv    (3 models)
├── model_comparison.csv      (All models)
├── best_regression_model.pkl (Saved model)
└── future_forecast.csv       (12-month predictions)
```

### 4. Visualization Data Flow

```python
# INPUT
├── monthly_sales.csv (historical data)
├── train_data.csv
├── test_data.csv
└── Prophet model (trained)

# PROCESSING
# 1. Historical plot
plt.plot(monthly_sales['Month'], monthly_sales['Sales'])

# 2. Forecast generation
future = pd.DataFrame({'ds': future_dates})
forecast = prophet_model.predict(future)

# 3. Confidence intervals
plt.fill_between(dates, forecast['yhat_lower'], forecast['yhat_upper'])

# OUTPUT → visualizations/
├── sales_trends.png
├── seasonality_analysis.png
├── monthly_patterns.png
├── category_breakdown.png
├── forecast_dashboard.png
├── actual_vs_predicted.png
├── future_forecast.png
└── model_comparison.png
```

---

## 🔄 Complete Data Transformation Journey

### Stage 1: Raw Order Data
```
Order ID | Order Date | Sales | Category | ...
---------|------------|-------|----------|----
CA-2016  | 11/8/2016  | 261.96| Furniture| ...
CA-2016  | 11/8/2016  | 731.94| Furniture| ...
...      | ...        | ...   | ...      | ...
```

### Stage 2: Monthly Aggregation
```
Month      | Sales      | Quantity | Profit    | Order_Count
-----------|------------|----------|-----------|------------
2014-01-01 | 16,509.25  | 103      | 2,956.37  | 154
2014-02-01 | 13,366.56  | 89       | 1,845.23  | 98
...        | ...        | ...      | ...       | ...
```

### Stage 3: Feature Engineering
```
Month      | Sales     | lag_1    | rolling_mean_3 | mom_growth | ...
-----------|-----------|----------|----------------|------------|----
2014-01-01 | 16,509.25 | NaN      | 16,509.25      | NaN        | ...
2014-02-01 | 13,366.56 | 16,509.25| 14,937.91      | -0.190     | ...
2014-03-01 | 10,372.25 | 13,366.56| 13,416.02      | -0.224     | ...
...        | ...       | ...      | ...            | ...        | ...
```

### Stage 4: Model Predictions
```
Month      | Actual    | Predicted | Lower_Bound | Upper_Bound
-----------|-----------|-----------|-------------|------------
2017-03-01 | 25,681.83 | 28,450.12 | 18,234.56   | 38,665.68
2017-04-01 | 42,036.48 | 39,821.45 | 29,605.32   | 50,037.58
...        | ...       | ...       | ...         | ...
```

### Stage 5: Future Forecast
```
Month      | Predicted_Sales | Lower_Bound | Upper_Bound
-----------|-----------------|-------------|------------
2018-01-01 | 35,234.56       | 25,123.45   | 45,345.67
2018-02-01 | 28,456.78       | 18,345.67   | 38,567.89
...        | ...             | ...         | ...
```

---

## 📊 Key Metrics & Performance

### Model Performance Summary
```
Model            | MAPE    | MAE        | RMSE       | R²
-----------------|---------|------------|------------|-------
Prophet ⭐       | 17.14%  | $12,024    | $15,639    | 0.5692
SARIMA           | 17.63%  | $11,713    | $13,996    | 0.6550
XGBoost          | 19.40%  | $13,738    | $18,649    | 0.3874
Random Forest    | 19.61%  | $14,269    | $20,175    | 0.2831
Seasonal Naive   | 22.32%  | $15,751    | $19,162    | 0.3533
```

### Business Metrics
```
Metric                    | Value
--------------------------|------------------
Total Sales (2014-2017)   | $2,297,200.86
Growth Rate               | 51.41%
Average Monthly Sales     | $47,858.35
Best Month (November)     | $88,115.27
Worst Month (February)    | $14,937.81
Top Category (Technology) | 36.4% of sales
```

---

## 🎯 Project Files Overview

```
x:/project/
│
├── 📄 Sample - Superstore.csv          # Original dataset
│
├── 🐍 Python Scripts
│   ├── data_preparation.py             # Data cleaning & aggregation
│   ├── eda_analysis.py                 # Exploratory analysis
│   ├── feature_engineering.py          # Feature creation
│   ├── model_evaluation.py             # Model comparison
│   ├── create_visualizations.py        # Chart generation
│   └── main.py                         # Complete pipeline
│
├── 🤖 Model Implementations
│   ├── models/baseline_model.py        # Simple baselines
│   ├── models/regression_model.py      # ML models
│   └── models/timeseries_model.py      # Time series models
│
├── 📊 Data Files
│   ├── data/daily_sales.csv
│   ├── data/weekly_sales.csv
│   ├── data/monthly_sales.csv
│   ├── data/train_data.csv
│   ├── data/test_data.csv
│   ├── data/features_train.csv
│   ├── data/features_test.csv
│   └── data/features_all.csv
│
├── 📈 Results
│   ├── results/baseline_results.csv
│   ├── results/regression_results.csv
│   ├── results/timeseries_results.csv
│   ├── results/model_comparison.csv
│   ├── results/best_regression_model.pkl
│   └── results/future_forecast.csv
│
├── 📊 Visualizations
│   ├── visualizations/sales_trends.png
│   ├── visualizations/seasonality_analysis.png
│   ├── visualizations/monthly_patterns.png
│   ├── visualizations/category_breakdown.png
│   ├── visualizations/forecast_dashboard.png
│   ├── visualizations/actual_vs_predicted.png
│   ├── visualizations/future_forecast.png
│   └── visualizations/model_comparison.png
│
├── 📚 Documentation
│   ├── README.md                       # Project overview
│   ├── business_report.md              # Executive summary
│   ├── requirements.txt                # Dependencies
│   └── Sales_Forecasting_Complete.ipynb # Interactive notebook
│
└── 📋 Reports
    └── reports/eda_summary.txt         # Statistical summary
```

---

## 🚀 How to Use This System

### Option 1: Run Complete Pipeline
```bash
python main.py
```

### Option 2: Run Individual Components
```bash
# Step-by-step execution
python data_preparation.py
python eda_analysis.py
python feature_engineering.py
python models/baseline_model.py
python models/regression_model.py
python models/timeseries_model.py
python model_evaluation.py
python create_visualizations.py
```

### Option 3: Interactive Notebook
```bash
jupyter notebook Sales_Forecasting_Complete.ipynb
```

---

## 📖 Understanding the Results

### Where to Find What

| Need | Location |
|------|----------|
| **Quick Overview** | `README.md` |
| **Business Insights** | `business_report.md` |
| **Future Predictions** | `results/future_forecast.csv` |
| **Model Performance** | `results/model_comparison.csv` |
| **Visual Charts** | `visualizations/` folder |
| **Interactive Learning** | `Sales_Forecasting_Complete.ipynb` |
| **Technical Details** | Implementation plan artifact |

---

**Created:** February 2026  
**Status:** ✅ Complete and Production-Ready  
**Best Model:** Facebook Prophet (17.14% MAPE)
