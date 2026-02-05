"""
Baseline Models for Sales Forecasting
Simple models for comparison baseline
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

def load_data():
    """Load train and test data"""
    print("Loading data...")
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

def naive_forecast(train, test):
    """Naive forecast: use last known value"""
    print("\n" + "="*70)
    print("NAIVE FORECAST")
    print("="*70)
    
    last_value = train['Sales'].iloc[-1]
    predictions = np.full(len(test), last_value)
    
    metrics = calculate_metrics(test['Sales'].values, predictions, 'Naive Forecast')
    
    return predictions, metrics

def moving_average_forecast(train, test, window=3):
    """Moving average forecast"""
    print("\n" + "="*70)
    print(f"MOVING AVERAGE FORECAST (window={window})")
    print("="*70)
    
    ma_value = train['Sales'].tail(window).mean()
    predictions = np.full(len(test), ma_value)
    
    metrics = calculate_metrics(test['Sales'].values, predictions, f'Moving Average ({window})')
    
    return predictions, metrics

def seasonal_naive_forecast(train, test):
    """Seasonal naive: use same month from previous year"""
    print("\n" + "="*70)
    print("SEASONAL NAIVE FORECAST")
    print("="*70)
    
    predictions = []
    
    # Combine train and test for easier indexing
    all_data = pd.concat([train, test])
    
    for i, row in test.iterrows():
        # Find same month from previous year
        current_month = row['Month']
        prev_year_month = current_month - pd.DateOffset(years=1)
        
        # Get sales from that month
        prev_sales = all_data[all_data['Month'] == prev_year_month]['Sales'].values
        
        if len(prev_sales) > 0:
            predictions.append(prev_sales[0])
        else:
            # Fallback to last known value
            predictions.append(train['Sales'].iloc[-1])
    
    predictions = np.array(predictions)
    metrics = calculate_metrics(test['Sales'].values, predictions, 'Seasonal Naive')
    
    return predictions, metrics

def main():
    """Main baseline models pipeline"""
    print("="*70)
    print("SALES FORECASTING - BASELINE MODELS")
    print("="*70)
    
    # Load data
    train, test = load_data()
    
    # Run baseline models
    results = []
    
    naive_pred, naive_metrics = naive_forecast(train, test)
    results.append(naive_metrics)
    
    ma3_pred, ma3_metrics = moving_average_forecast(train, test, window=3)
    results.append(ma3_metrics)
    
    ma6_pred, ma6_metrics = moving_average_forecast(train, test, window=6)
    results.append(ma6_metrics)
    
    seasonal_pred, seasonal_metrics = seasonal_naive_forecast(train, test)
    results.append(seasonal_metrics)
    
    # Save results
    results_df = pd.DataFrame(results)
    results_df.to_csv('results/baseline_results.csv', index=False)
    
    print("\n" + "="*70)
    print("BASELINE MODELS COMPLETE!")
    print("="*70)
    print("\nResults saved to results/baseline_results.csv")

if __name__ == "__main__":
    main()
