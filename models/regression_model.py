"""
Machine Learning Regression Models for Sales Forecasting
Linear Regression, Random Forest, and XGBoost
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import xgboost as xgb
import pickle
import warnings
warnings.filterwarnings('ignore')

def load_data():
    """Load feature-engineered data"""
    print("Loading feature-engineered data...")
    train = pd.read_csv('data/features_train.csv', parse_dates=['Month'])
    test = pd.read_csv('data/features_test.csv', parse_dates=['Month'])
    
    print(f"✓ Training set: {len(train)} records")
    print(f"✓ Test set: {len(test)} records")
    
    return train, test

def prepare_features(train, test):
    """Prepare features and target"""
    # Columns to exclude
    exclude_cols = ['Month', 'Sales', 'Quantity', 'Profit', 'Order_Count']
    
    feature_cols = [col for col in train.columns if col not in exclude_cols]
    
    X_train = train[feature_cols]
    y_train = train['Sales']
    
    X_test = test[feature_cols]
    y_test = test['Sales']
    
    print(f"\n✓ Features: {len(feature_cols)} columns")
    print(f"✓ Target: Sales")
    
    return X_train, y_train, X_test, y_test, feature_cols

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

def train_linear_regression(X_train, y_train, X_test, y_test):
    """Train Linear Regression model"""
    print("\n" + "="*70)
    print("LINEAR REGRESSION")
    print("="*70)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    metrics = calculate_metrics(y_test, predictions, 'Linear Regression')
    
    return model, predictions, metrics

def train_random_forest(X_train, y_train, X_test, y_test):
    """Train Random Forest model"""
    print("\n" + "="*70)
    print("RANDOM FOREST")
    print("="*70)
    
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    metrics = calculate_metrics(y_test, predictions, 'Random Forest')
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'Feature': X_train.columns,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    print("\nTop 10 Important Features:")
    for idx, row in feature_importance.head(10).iterrows():
        print(f"  {row['Feature']}: {row['Importance']:.4f}")
    
    return model, predictions, metrics, feature_importance

def train_xgboost(X_train, y_train, X_test, y_test):
    """Train XGBoost model"""
    print("\n" + "="*70)
    print("XGBOOST")
    print("="*70)
    
    model = xgb.XGBRegressor(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    metrics = calculate_metrics(y_test, predictions, 'XGBoost')
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'Feature': X_train.columns,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    print("\nTop 10 Important Features:")
    for idx, row in feature_importance.head(10).iterrows():
        print(f"  {row['Feature']}: {row['Importance']:.4f}")
    
    return model, predictions, metrics, feature_importance

def main():
    """Main regression models pipeline"""
    print("="*70)
    print("SALES FORECASTING - REGRESSION MODELS")
    print("="*70)
    
    # Load data
    train, test = load_data()
    
    # Prepare features
    X_train, y_train, X_test, y_test, feature_cols = prepare_features(train, test)
    
    # Train models
    results = []
    
    lr_model, lr_pred, lr_metrics = train_linear_regression(X_train, y_train, X_test, y_test)
    results.append(lr_metrics)
    
    rf_model, rf_pred, rf_metrics, rf_importance = train_random_forest(X_train, y_train, X_test, y_test)
    results.append(rf_metrics)
    
    xgb_model, xgb_pred, xgb_metrics, xgb_importance = train_xgboost(X_train, y_train, X_test, y_test)
    results.append(xgb_metrics)
    
    # Save results
    results_df = pd.DataFrame(results)
    results_df.to_csv('results/regression_results.csv', index=False)
    
    # Save best model (based on MAPE)
    best_model_idx = results_df['MAPE'].idxmin()
    best_model_name = results_df.loc[best_model_idx, 'Model']
    
    if best_model_name == 'Linear Regression':
        best_model = lr_model
    elif best_model_name == 'Random Forest':
        best_model = rf_model
    else:
        best_model = xgb_model
    
    with open('results/best_regression_model.pkl', 'wb') as f:
        pickle.dump(best_model, f)
    
    print("\n" + "="*70)
    print("REGRESSION MODELS COMPLETE!")
    print("="*70)
    print(f"\nBest model: {best_model_name}")
    print("Results saved to results/regression_results.csv")
    print("Best model saved to results/best_regression_model.pkl")

if __name__ == "__main__":
    main()
