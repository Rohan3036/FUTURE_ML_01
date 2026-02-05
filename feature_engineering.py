"""
Feature Engineering for Sales Forecasting
Creates time-based features, lag features, and rolling statistics
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

def load_data():
    """Load monthly sales data"""
    print("Loading monthly sales data...")
    monthly = pd.read_csv('data/monthly_sales.csv', parse_dates=['Month'])
    print(f"✓ Loaded {len(monthly)} monthly records")
    return monthly

def create_time_features(df):
    """Create time-based features"""
    print("\nCreating time-based features...")
    
    df = df.copy()
    
    # Extract date components
    df['Year'] = df['Month'].dt.year
    df['Month_Num'] = df['Month'].dt.month
    df['Quarter'] = df['Month'].dt.quarter
    df['Day_of_Year'] = df['Month'].dt.dayofyear
    df['Week_of_Year'] = df['Month'].dt.isocalendar().week
    
    # Cyclical encoding for month (to capture seasonality)
    df['Month_Sin'] = np.sin(2 * np.pi * df['Month_Num'] / 12)
    df['Month_Cos'] = np.cos(2 * np.pi * df['Month_Num'] / 12)
    
    # Quarter encoding
    df['Quarter_Sin'] = np.sin(2 * np.pi * df['Quarter'] / 4)
    df['Quarter_Cos'] = np.cos(2 * np.pi * df['Quarter'] / 4)
    
    # Time index (months since start)
    df['Time_Index'] = range(len(df))
    
    # Binary indicators
    df['Is_Q4'] = (df['Quarter'] == 4).astype(int)  # Holiday season
    df['Is_Year_End'] = (df['Month_Num'] == 12).astype(int)
    df['Is_Year_Start'] = (df['Month_Num'] == 1).astype(int)
    
    print(f"✓ Created {len([c for c in df.columns if c not in ['Month', 'Sales', 'Quantity', 'Profit', 'Order_Count']])} time features")
    
    return df

def create_lag_features(df, target_col='Sales', lags=[1, 2, 3, 6, 12]):
    """Create lag features"""
    print(f"\nCreating lag features for {target_col}...")
    
    df = df.copy()
    
    for lag in lags:
        df[f'lag_{lag}'] = df[target_col].shift(lag)
    
    print(f"✓ Created {len(lags)} lag features")
    
    return df

def create_rolling_features(df, target_col='Sales', windows=[3, 6, 12]):
    """Create rolling statistics features"""
    print(f"\nCreating rolling features for {target_col}...")
    
    df = df.copy()
    
    for window in windows:
        # Rolling mean
        df[f'rolling_mean_{window}'] = df[target_col].rolling(window=window, min_periods=1).mean()
        
        # Rolling std
        df[f'rolling_std_{window}'] = df[target_col].rolling(window=window, min_periods=1).std()
        
        # Rolling min/max
        df[f'rolling_min_{window}'] = df[target_col].rolling(window=window, min_periods=1).min()
        df[f'rolling_max_{window}'] = df[target_col].rolling(window=window, min_periods=1).max()
    
    print(f"✓ Created {len(windows) * 4} rolling features")
    
    return df

def create_growth_features(df, target_col='Sales'):
    """Create growth and momentum features"""
    print(f"\nCreating growth features for {target_col}...")
    
    df = df.copy()
    
    # Month-over-month growth
    df['mom_growth'] = df[target_col].pct_change()
    
    # Year-over-year growth (12 months)
    df['yoy_growth'] = df[target_col].pct_change(periods=12)
    
    # Momentum (difference from moving average)
    df['momentum_3'] = df[target_col] - df[target_col].rolling(window=3, min_periods=1).mean()
    df['momentum_6'] = df[target_col] - df[target_col].rolling(window=6, min_periods=1).mean()
    
    print(f"✓ Created 4 growth features")
    
    return df

def create_all_features(df):
    """Create all features"""
    print("\n" + "="*70)
    print("FEATURE ENGINEERING PIPELINE")
    print("="*70)
    
    # Create features
    df = create_time_features(df)
    df = create_lag_features(df, target_col='Sales')
    df = create_rolling_features(df, target_col='Sales')
    df = create_growth_features(df, target_col='Sales')
    
    # Fill NaN values created by lag/rolling features
    # For initial rows, use forward fill then backward fill
    df = df.bfill().ffill()
    
    print(f"\n✓ Total features created: {len(df.columns)} columns")
    
    return df

def split_features_target(df, target_col='Sales'):
    """Split into features and target"""
    print("\nSplitting features and target...")
    
    # Columns to exclude from features
    exclude_cols = ['Month', 'Sales', 'Quantity', 'Profit', 'Order_Count']
    
    feature_cols = [col for col in df.columns if col not in exclude_cols]
    
    X = df[feature_cols]
    y = df[target_col]
    
    print(f"✓ Features: {len(feature_cols)} columns")
    print(f"✓ Target: {target_col}")
    
    return X, y, feature_cols

def main():
    """Main feature engineering pipeline"""
    print("="*70)
    print("SALES FORECASTING - FEATURE ENGINEERING")
    print("="*70)
    
    # Load data
    monthly = load_data()
    
    # Create all features
    monthly_features = create_all_features(monthly)
    
    # Split into train and test (same split as before: 80/20)
    split_idx = int(len(monthly_features) * 0.8)
    
    train = monthly_features.iloc[:split_idx].copy()
    test = monthly_features.iloc[split_idx:].copy()
    
    print("\n" + "="*70)
    print("TRAIN/TEST SPLIT")
    print("="*70)
    print(f"Training set: {len(train)} records ({train['Month'].min()} to {train['Month'].max()})")
    print(f"Test set: {len(test)} records ({test['Month'].min()} to {test['Month'].max()})")
    
    # Save feature datasets
    print("\n" + "="*70)
    print("SAVING FEATURE DATASETS")
    print("="*70)
    
    train.to_csv('data/features_train.csv', index=False)
    print("✓ Saved data/features_train.csv")
    
    test.to_csv('data/features_test.csv', index=False)
    print("✓ Saved data/features_test.csv")
    
    monthly_features.to_csv('data/features_all.csv', index=False)
    print("✓ Saved data/features_all.csv")
    
    # Display feature summary
    print("\n" + "="*70)
    print("FEATURE SUMMARY")
    print("="*70)
    
    X_train, y_train, feature_cols = split_features_target(train)
    
    print("\nFeature Categories:")
    print(f"  - Time features: {len([c for c in feature_cols if any(x in c for x in ['Year', 'Month', 'Quarter', 'Time', 'Is_'])])}")
    print(f"  - Lag features: {len([c for c in feature_cols if 'lag_' in c])}")
    print(f"  - Rolling features: {len([c for c in feature_cols if 'rolling_' in c])}")
    print(f"  - Growth features: {len([c for c in feature_cols if any(x in c for x in ['growth', 'momentum'])])}")
    
    print("\n" + "="*70)
    print("FEATURE ENGINEERING COMPLETE!")
    print("="*70)

if __name__ == "__main__":
    main()
