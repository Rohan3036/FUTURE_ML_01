"""
Create Business-Friendly Visualizations
Generates forecast dashboards and comparison charts
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from prophet import Prophet
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def load_data():
    """Load all necessary data"""
    print("Loading data...")
    train = pd.read_csv('data/train_data.csv', parse_dates=['Month'])
    test = pd.read_csv('data/test_data.csv', parse_dates=['Month'])
    monthly = pd.read_csv('data/monthly_sales.csv', parse_dates=['Month'])
    
    return train, test, monthly

def train_best_model(train):
    """Train the best model (Prophet)"""
    print("\nTraining Prophet model for forecasting...")
    
    prophet_train = pd.DataFrame({
        'ds': train['Month'],
        'y': train['Sales']
    })
    
    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False,
        seasonality_mode='multiplicative'
    )
    
    model.fit(prophet_train)
    
    return model

def create_forecast_dashboard(train, test, monthly, model):
    """Create comprehensive forecast dashboard"""
    print("\nCreating forecast dashboard...")
    
    # Create future dataframe for predictions
    future = pd.DataFrame({'ds': test['Month']})
    forecast = model.predict(future)
    
    # Also get predictions for training period
    train_future = pd.DataFrame({'ds': train['Month']})
    train_forecast = model.predict(train_future)
    
    fig, axes = plt.subplots(2, 1, figsize=(16, 10))
    fig.suptitle('Sales Forecast Dashboard - Prophet Model', fontsize=18, fontweight='bold', y=0.995)
    
    # Full time series with forecast
    axes[0].plot(monthly['Month'], monthly['Sales'], 'o-', linewidth=2.5, markersize=5, 
                color='#2E86AB', label='Historical Sales', alpha=0.8)
    axes[0].plot(test['Month'], forecast['yhat'], 's-', linewidth=2.5, markersize=6,
                color='#D62246', label='Forecast', alpha=0.9)
    axes[0].fill_between(test['Month'], forecast['yhat_lower'], forecast['yhat_upper'],
                         alpha=0.3, color='#D62246', label='Confidence Interval (95%)')
    axes[0].axvline(x=train['Month'].iloc[-1], color='black', linestyle='--', linewidth=2, 
                   label='Train/Test Split')
    axes[0].set_title('Historical Sales and Future Forecast', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Date', fontsize=11)
    axes[0].set_ylabel('Sales ($)', fontsize=11)
    axes[0].legend(loc='upper left', fontsize=10)
    axes[0].grid(True, alpha=0.3)
    axes[0].tick_params(axis='x', rotation=45)
    
    # Actual vs Predicted (Test Set)
    axes[1].plot(test['Month'], test['Sales'], 'o-', linewidth=2.5, markersize=7,
                color='#2E86AB', label='Actual Sales', alpha=0.8)
    axes[1].plot(test['Month'], forecast['yhat'], 's-', linewidth=2.5, markersize=7,
                color='#D62246', label='Predicted Sales', alpha=0.9)
    axes[1].fill_between(test['Month'], forecast['yhat_lower'], forecast['yhat_upper'],
                         alpha=0.3, color='#D62246')
    axes[1].set_title('Actual vs Predicted Sales (Test Period)', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Date', fontsize=11)
    axes[1].set_ylabel('Sales ($)', fontsize=11)
    axes[1].legend(loc='upper left', fontsize=10)
    axes[1].grid(True, alpha=0.3)
    axes[1].tick_params(axis='x', rotation=45)
    
    # Add annotations for key metrics
    mape = np.mean(np.abs((test['Sales'].values - forecast['yhat'].values) / test['Sales'].values)) * 100
    mae = np.mean(np.abs(test['Sales'].values - forecast['yhat'].values))
    
    textstr = f'MAPE: {mape:.2f}%\nMAE: ${mae:,.0f}'
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
    axes[1].text(0.02, 0.98, textstr, transform=axes[1].transAxes, fontsize=11,
                verticalalignment='top', bbox=props, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('visualizations/forecast_dashboard.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/forecast_dashboard.png")
    plt.close()
    
    return forecast

def create_actual_vs_predicted(test, forecast):
    """Create actual vs predicted comparison"""
    print("\nCreating actual vs predicted visualization...")
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Forecast Accuracy Analysis', fontsize=18, fontweight='bold')
    
    # Scatter plot
    axes[0].scatter(test['Sales'], forecast['yhat'], s=100, alpha=0.6, color='#2E86AB', edgecolors='black')
    
    # Perfect prediction line
    min_val = min(test['Sales'].min(), forecast['yhat'].min())
    max_val = max(test['Sales'].max(), forecast['yhat'].max())
    axes[0].plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2, label='Perfect Prediction')
    
    axes[0].set_xlabel('Actual Sales ($)', fontsize=12, fontweight='bold')
    axes[0].set_ylabel('Predicted Sales ($)', fontsize=12, fontweight='bold')
    axes[0].set_title('Actual vs Predicted Sales', fontsize=14, fontweight='bold')
    axes[0].legend(fontsize=11)
    axes[0].grid(True, alpha=0.3)
    
    # Residuals plot
    residuals = test['Sales'].values - forecast['yhat'].values
    axes[1].scatter(forecast['yhat'], residuals, s=100, alpha=0.6, color='#06A77D', edgecolors='black')
    axes[1].axhline(y=0, color='red', linestyle='--', linewidth=2)
    axes[1].set_xlabel('Predicted Sales ($)', fontsize=12, fontweight='bold')
    axes[1].set_ylabel('Residuals ($)', fontsize=12, fontweight='bold')
    axes[1].set_title('Residual Plot', fontsize=14, fontweight='bold')
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('visualizations/actual_vs_predicted.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/actual_vs_predicted.png")
    plt.close()

def create_future_forecast(train, test, model):
    """Create extended future forecast"""
    print("\nCreating future forecast (next 12 months)...")
    
    # Combine train and test
    all_data = pd.concat([train, test])
    
    # Create future dates (12 months ahead)
    last_date = all_data['Month'].max()
    future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), periods=12, freq='MS')
    
    future = pd.DataFrame({'ds': future_dates})
    forecast = model.predict(future)
    
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # Historical data
    ax.plot(all_data['Month'], all_data['Sales'], 'o-', linewidth=2.5, markersize=5,
           color='#2E86AB', label='Historical Sales', alpha=0.8)
    
    # Future forecast
    ax.plot(future_dates, forecast['yhat'], 's-', linewidth=2.5, markersize=6,
           color='#F18F01', label='Future Forecast (12 months)', alpha=0.9)
    ax.fill_between(future_dates, forecast['yhat_lower'], forecast['yhat_upper'],
                    alpha=0.3, color='#F18F01', label='Confidence Interval (95%)')
    
    ax.axvline(x=last_date, color='black', linestyle='--', linewidth=2, label='Current Date')
    
    ax.set_title('Sales Forecast - Next 12 Months', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Sales ($)', fontsize=12)
    ax.legend(loc='upper left', fontsize=11)
    ax.grid(True, alpha=0.3)
    ax.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('visualizations/future_forecast.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/future_forecast.png")
    plt.close()
    
    # Save forecast data
    forecast_df = pd.DataFrame({
        'Month': future_dates,
        'Predicted_Sales': forecast['yhat'],
        'Lower_Bound': forecast['yhat_lower'],
        'Upper_Bound': forecast['yhat_upper']
    })
    forecast_df.to_csv('results/future_forecast.csv', index=False)
    print("✓ Saved results/future_forecast.csv")
    
    return forecast_df

def main():
    """Main visualization pipeline"""
    print("="*80)
    print("SALES FORECASTING - BUSINESS VISUALIZATIONS")
    print("="*80)
    
    # Load data
    train, test, monthly = load_data()
    
    # Train best model
    model = train_best_model(train)
    
    # Create visualizations
    forecast = create_forecast_dashboard(train, test, monthly, model)
    create_actual_vs_predicted(test, forecast)
    future_forecast = create_future_forecast(train, test, model)
    
    print("\n" + "="*80)
    print("BUSINESS VISUALIZATIONS COMPLETE!")
    print("="*80)
    print("\nGenerated visualizations:")
    print("  - visualizations/forecast_dashboard.png")
    print("  - visualizations/actual_vs_predicted.png")
    print("  - visualizations/future_forecast.png")
    print("\nFuture forecast saved to: results/future_forecast.csv")

if __name__ == "__main__":
    main()
