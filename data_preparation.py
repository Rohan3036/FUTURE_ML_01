"""
Data Preparation Script for Sales Forecasting
Cleans and prepares the Superstore dataset for time-series analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def load_data(filepath='Sample - Superstore.csv'):
    """Load the Superstore dataset"""
    print("Loading dataset...")
    df = pd.read_csv(filepath, encoding='latin1')
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns")
    return df

def clean_data(df):
    """Clean and preprocess the data"""
    print("\nCleaning data...")
    
    # Convert date columns to datetime
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    
    # Sort by date
    df = df.sort_values('Order Date').reset_index(drop=True)
    
    # Check for missing values
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(f"Missing values found:\n{missing[missing > 0]}")
    else:
        print("No missing values found")
    
    # Remove any duplicates
    initial_rows = len(df)
    df = df.drop_duplicates()
    if len(df) < initial_rows:
        print(f"Removed {initial_rows - len(df)} duplicate rows")
    
    return df

def aggregate_daily_sales(df):
    """Aggregate sales by day"""
    print("\nAggregating daily sales...")
    
    daily = df.groupby('Order Date').agg({
        'Sales': 'sum',
        'Quantity': 'sum',
        'Profit': 'sum',
        'Order ID': 'count'
    }).reset_index()
    
    daily.columns = ['Order Date', 'Sales', 'Quantity', 'Profit', 'Order_Count']
    
    # Fill missing dates with 0 sales
    date_range = pd.date_range(start=daily['Order Date'].min(), 
                               end=daily['Order Date'].max(), 
                               freq='D')
    daily = daily.set_index('Order Date').reindex(date_range, fill_value=0).reset_index()
    daily.columns = ['Order Date', 'Sales', 'Quantity', 'Profit', 'Order_Count']
    
    print(f"Created {len(daily)} daily records")
    return daily

def aggregate_weekly_sales(df):
    """Aggregate sales by week"""
    print("\nAggregating weekly sales...")
    
    df['Week'] = df['Order Date'].dt.to_period('W').dt.to_timestamp()
    
    weekly = df.groupby('Week').agg({
        'Sales': 'sum',
        'Quantity': 'sum',
        'Profit': 'sum',
        'Order ID': 'count'
    }).reset_index()
    
    weekly.columns = ['Week', 'Sales', 'Quantity', 'Profit', 'Order_Count']
    
    print(f"Created {len(weekly)} weekly records")
    return weekly

def aggregate_monthly_sales(df):
    """Aggregate sales by month"""
    print("\nAggregating monthly sales...")
    
    df['Month'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()
    
    monthly = df.groupby('Month').agg({
        'Sales': 'sum',
        'Quantity': 'sum',
        'Profit': 'sum',
        'Order ID': 'count'
    }).reset_index()
    
    monthly.columns = ['Month', 'Sales', 'Quantity', 'Profit', 'Order_Count']
    
    print(f"Created {len(monthly)} monthly records")
    return monthly

def create_category_aggregates(df):
    """Create aggregates by category"""
    print("\nCreating category-level aggregates...")
    
    # Monthly sales by category
    df['Month'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()
    
    category_monthly = df.groupby(['Month', 'Category']).agg({
        'Sales': 'sum',
        'Quantity': 'sum',
        'Profit': 'sum'
    }).reset_index()
    
    print(f"Created {len(category_monthly)} category-month records")
    return category_monthly

def split_train_test(df, date_column, test_size=0.2):
    """Split data into train and test sets based on time"""
    print(f"\nSplitting data (test size: {test_size*100}%)...")
    
    # Calculate split point
    split_idx = int(len(df) * (1 - test_size))
    
    train = df.iloc[:split_idx].copy()
    test = df.iloc[split_idx:].copy()
    
    print(f"Training set: {len(train)} records ({train[date_column].min()} to {train[date_column].max()})")
    print(f"Test set: {len(test)} records ({test[date_column].min()} to {test[date_column].max()})")
    
    return train, test

def main():
    """Main data preparation pipeline"""
    print("="*60)
    print("SALES FORECASTING - DATA PREPARATION")
    print("="*60)
    
    # Load and clean data
    df = load_data()
    df_clean = clean_data(df)
    
    # Create aggregations
    daily_sales = aggregate_daily_sales(df_clean)
    weekly_sales = aggregate_weekly_sales(df_clean)
    monthly_sales = aggregate_monthly_sales(df_clean)
    category_monthly = create_category_aggregates(df_clean)
    
    # Save aggregated data
    print("\n" + "="*60)
    print("Saving processed data...")
    
    daily_sales.to_csv('data/daily_sales.csv', index=False)
    print("✓ Saved data/daily_sales.csv")
    
    weekly_sales.to_csv('data/weekly_sales.csv', index=False)
    print("✓ Saved data/weekly_sales.csv")
    
    monthly_sales.to_csv('data/monthly_sales.csv', index=False)
    print("✓ Saved data/monthly_sales.csv")
    
    category_monthly.to_csv('data/category_monthly.csv', index=False)
    print("✓ Saved data/category_monthly.csv")
    
    # Create train/test splits for monthly data (most common for business forecasting)
    train, test = split_train_test(monthly_sales, 'Month', test_size=0.2)
    
    train.to_csv('data/train_data.csv', index=False)
    print("✓ Saved data/train_data.csv")
    
    test.to_csv('data/test_data.csv', index=False)
    print("✓ Saved data/test_data.csv")
    
    # Summary statistics
    print("\n" + "="*60)
    print("DATA SUMMARY")
    print("="*60)
    print(f"\nOriginal dataset: {len(df_clean)} orders")
    print(f"Date range: {df_clean['Order Date'].min().date()} to {df_clean['Order Date'].max().date()}")
    print(f"Total Sales: ${df_clean['Sales'].sum():,.2f}")
    print(f"Total Profit: ${df_clean['Profit'].sum():,.2f}")
    print(f"Average Order Value: ${df_clean['Sales'].mean():,.2f}")
    print(f"\nCategories: {', '.join(df_clean['Category'].unique())}")
    print(f"Regions: {', '.join(df_clean['Region'].unique())}")
    print(f"Segments: {', '.join(df_clean['Segment'].unique())}")
    
    print("\n" + "="*60)
    print("DATA PREPARATION COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
