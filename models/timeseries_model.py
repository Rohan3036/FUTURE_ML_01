"""
Time Series Models for Sales Forecasting
ARIMA, SARIMA, and Prophet models
"""

import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

def load_data():
    """Load monthly sales data"""
    print("Loading monthly sales data...")
    train = pd.read_csv('data/train_data.csv', parse_dates=['Month'])
    test = pd.read_csv('data/test_data.csv', parse_dates=['Month'])
    
    print(f"✓ Training set: {len(train)} records")
    print(f"✓ Test set: {len(test)} records")
    
    return train, test

def calculate_metrics(y_true, y_pred, model_name):
    """Calculate evaluation metrics"""
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    r2 = r2_score(y_true, y_pred)
    
    print(f"\n{model_name} Performance:")
    print(f"  MAE:  ${mae:,.2f}")
    print(f"  RMSE: ${rmse:,.2f}")
    print(f"  MAPE: {mape:.2f}%")
    print(f"  R²:   {r2:.4f}")
    
    return {'Model': model_name, 'MAE': mae, 'RMSE': rmse, 'MAPE': mape, 'R2': r2}

def train_arima(train, test):
    """Train ARIMA model"""
    print("\n" + "="*70)
    print("ARIMA MODEL")
    print("="*70)
    
    # Prepare data
    y_train = train['Sales'].values
    
    # Fit ARIMA model (p=1, d=1, q=1)
    model = ARIMA(y_train, order=(1, 1, 1))
    fitted_model = model.fit()
    
    # Forecast
    forecast = fitted_model.forecast(steps=len(test))
    
    metrics = calculate_metrics(test['Sales'].values, forecast, 'ARIMA(1,1,1)')
    
    return fitted_model, forecast, metrics

def train_sarima(train, test):
    """Train SARIMA model with seasonality"""
    print("\n" + "="*70)
    print("SARIMA MODEL")
    print("="*70)
    
    # Prepare data
    y_train = train['Sales'].values
    
    # Fit SARIMA model with seasonal component (12 months)
    # order=(1,1,1), seasonal_order=(1,1,1,12)
    model = SARIMAX(y_train, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12))
    fitted_model = model.fit(disp=False)
    
    # Forecast
    forecast = fitted_model.forecast(steps=len(test))
    
    metrics = calculate_metrics(test['Sales'].values, forecast, 'SARIMA(1,1,1)(1,1,1,12)')
    
    return fitted_model, forecast, metrics

def train_prophet(train, test):
    """Train Facebook Prophet model"""
    print("\n" + "="*70)
    print("PROPHET MODEL")
    print("="*70)
    
    # Prepare data for Prophet (requires 'ds' and 'y' columns)
    prophet_train = pd.DataFrame({
        'ds': train['Month'],
        'y': train['Sales']
    })
    
    # Initialize and fit model
    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False,
        seasonality_mode='multiplicative'
    )
    
    model.fit(prophet_train)
    
    # Create future dataframe
    future = pd.DataFrame({
        'ds': test['Month']
    })
    
    # Forecast
    forecast = model.predict(future)
    predictions = forecast['yhat'].values
    
    metrics = calculate_metrics(test['Sales'].values, predictions, 'Prophet')
    
    return model, predictions, metrics, forecast

def main():
    """Main time series models pipeline"""
    print("="*70)
    print("SALES FORECASTING - TIME SERIES MODELS")
    print("="*70)
    
    # Load data
    train, test = load_data()
    
    # Train models
    results = []
    
    try:
        arima_model, arima_pred, arima_metrics = train_arima(train, test)
        results.append(arima_metrics)
    except Exception as e:
        print(f"\nARIMA failed: {e}")
    
    try:
        sarima_model, sarima_pred, sarima_metrics = train_sarima(train, test)
        results.append(sarima_metrics)
    except Exception as e:
        print(f"\nSARIMA failed: {e}")
    
    try:
        prophet_model, prophet_pred, prophet_metrics, prophet_forecast = train_prophet(train, test)
        results.append(prophet_metrics)
    except Exception as e:
        print(f"\nProphet failed: {e}")
    
    # Save results
    if results:
        results_df = pd.DataFrame(results)
        results_df.to_csv('results/timeseries_results.csv', index=False)
        
        print("\n" + "="*70)
        print("TIME SERIES MODELS COMPLETE!")
        print("="*70)
        print("\nResults saved to results/timeseries_results.csv")
    else:
        print("\n" + "="*70)
        print("NO MODELS COMPLETED SUCCESSFULLY")
        print("="*70)

if __name__ == "__main__":
    main()
