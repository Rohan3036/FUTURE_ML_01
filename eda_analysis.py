"""
Exploratory Data Analysis for Sales Forecasting
Analyzes sales patterns, trends, and seasonality
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose
import warnings
warnings.filterwarnings('ignore')

# Set style for professional visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def load_data():
    """Load processed data"""
    print("Loading processed data...")
    daily = pd.read_csv('data/daily_sales.csv', parse_dates=['Order Date'])
    monthly = pd.read_csv('data/monthly_sales.csv', parse_dates=['Month'])
    category = pd.read_csv('data/category_monthly.csv', parse_dates=['Month'])
    
    print(f"✓ Loaded daily data: {len(daily)} records")
    print(f"✓ Loaded monthly data: {len(monthly)} records")
    print(f"✓ Loaded category data: {len(category)} records")
    
    return daily, monthly, category

def plot_overall_trends(monthly):
    """Plot overall sales trends"""
    print("\nCreating overall trends visualization...")
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle('Sales Performance Overview', fontsize=18, fontweight='bold', y=0.995)
    
    # Sales over time
    axes[0, 0].plot(monthly['Month'], monthly['Sales'], linewidth=2.5, color='#2E86AB', marker='o', markersize=4)
    axes[0, 0].set_title('Monthly Sales Trend', fontsize=14, fontweight='bold')
    axes[0, 0].set_xlabel('Date', fontsize=11)
    axes[0, 0].set_ylabel('Sales ($)', fontsize=11)
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Profit over time
    axes[0, 1].plot(monthly['Month'], monthly['Profit'], linewidth=2.5, color='#06A77D', marker='o', markersize=4)
    axes[0, 1].set_title('Monthly Profit Trend', fontsize=14, fontweight='bold')
    axes[0, 1].set_xlabel('Date', fontsize=11)
    axes[0, 1].set_ylabel('Profit ($)', fontsize=11)
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Order count over time
    axes[1, 0].plot(monthly['Month'], monthly['Order_Count'], linewidth=2.5, color='#D62246', marker='o', markersize=4)
    axes[1, 0].set_title('Monthly Order Count', fontsize=14, fontweight='bold')
    axes[1, 0].set_xlabel('Date', fontsize=11)
    axes[1, 0].set_ylabel('Number of Orders', fontsize=11)
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # Sales distribution
    axes[1, 1].hist(monthly['Sales'], bins=20, color='#F18F01', edgecolor='black', alpha=0.7)
    axes[1, 1].axvline(monthly['Sales'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: ${monthly["Sales"].mean():,.0f}')
    axes[1, 1].set_title('Sales Distribution', fontsize=14, fontweight='bold')
    axes[1, 1].set_xlabel('Sales ($)', fontsize=11)
    axes[1, 1].set_ylabel('Frequency', fontsize=11)
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('visualizations/sales_trends.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/sales_trends.png")
    plt.close()

def plot_seasonality_analysis(monthly):
    """Analyze and plot seasonality patterns"""
    print("\nCreating seasonality analysis...")
    
    # Prepare data for decomposition
    monthly_ts = monthly.set_index('Month')['Sales']
    
    # Seasonal decomposition
    decomposition = seasonal_decompose(monthly_ts, model='additive', period=12)
    
    fig, axes = plt.subplots(4, 1, figsize=(16, 12))
    fig.suptitle('Time Series Decomposition - Sales', fontsize=18, fontweight='bold', y=0.995)
    
    # Original
    axes[0].plot(decomposition.observed, linewidth=2, color='#2E86AB')
    axes[0].set_ylabel('Observed', fontsize=11, fontweight='bold')
    axes[0].grid(True, alpha=0.3)
    
    # Trend
    axes[1].plot(decomposition.trend, linewidth=2, color='#06A77D')
    axes[1].set_ylabel('Trend', fontsize=11, fontweight='bold')
    axes[1].grid(True, alpha=0.3)
    
    # Seasonal
    axes[2].plot(decomposition.seasonal, linewidth=2, color='#F18F01')
    axes[2].set_ylabel('Seasonal', fontsize=11, fontweight='bold')
    axes[2].grid(True, alpha=0.3)
    
    # Residual
    axes[3].plot(decomposition.resid, linewidth=2, color='#D62246')
    axes[3].set_ylabel('Residual', fontsize=11, fontweight='bold')
    axes[3].set_xlabel('Date', fontsize=11)
    axes[3].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('visualizations/seasonality_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/seasonality_analysis.png")
    plt.close()
    
    # Monthly patterns
    monthly['Month_Num'] = pd.to_datetime(monthly['Month']).dt.month
    monthly_avg = monthly.groupby('Month_Num')['Sales'].mean()
    
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(monthly_avg.index, monthly_avg.values, color='#2E86AB', edgecolor='black', alpha=0.8)
    ax.set_title('Average Sales by Month', fontsize=16, fontweight='bold')
    ax.set_xlabel('Month', fontsize=12)
    ax.set_ylabel('Average Sales ($)', fontsize=12)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    ax.grid(True, alpha=0.3, axis='y')
    
    # Highlight highest and lowest months
    max_idx = monthly_avg.idxmax()
    min_idx = monthly_avg.idxmin()
    bars[max_idx-1].set_color('#06A77D')
    bars[min_idx-1].set_color('#D62246')
    
    plt.tight_layout()
    plt.savefig('visualizations/monthly_patterns.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/monthly_patterns.png")
    plt.close()

def plot_category_analysis(category):
    """Analyze sales by category"""
    print("\nCreating category analysis...")
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Sales Analysis by Category', fontsize=18, fontweight='bold')
    
    # Category trends over time
    for cat in category['Category'].unique():
        cat_data = category[category['Category'] == cat]
        axes[0].plot(cat_data['Month'], cat_data['Sales'], marker='o', linewidth=2.5, label=cat, markersize=4)
    
    axes[0].set_title('Sales Trends by Category', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Date', fontsize=11)
    axes[0].set_ylabel('Sales ($)', fontsize=11)
    axes[0].legend(fontsize=11)
    axes[0].grid(True, alpha=0.3)
    axes[0].tick_params(axis='x', rotation=45)
    
    # Total sales by category
    category_totals = category.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    colors = ['#2E86AB', '#06A77D', '#F18F01']
    bars = axes[1].bar(category_totals.index, category_totals.values, color=colors, edgecolor='black', alpha=0.8)
    axes[1].set_title('Total Sales by Category', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Category', fontsize=11)
    axes[1].set_ylabel('Total Sales ($)', fontsize=11)
    axes[1].grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width()/2., height,
                    f'${height:,.0f}',
                    ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('visualizations/category_breakdown.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/category_breakdown.png")
    plt.close()

def generate_statistics_report(monthly, category):
    """Generate statistical summary report"""
    print("\nGenerating statistics report...")
    
    report = []
    report.append("="*70)
    report.append("EXPLORATORY DATA ANALYSIS - STATISTICAL SUMMARY")
    report.append("="*70)
    report.append("")
    
    # Overall statistics
    report.append("OVERALL SALES STATISTICS")
    report.append("-"*70)
    report.append(f"Total Sales: ${monthly['Sales'].sum():,.2f}")
    report.append(f"Average Monthly Sales: ${monthly['Sales'].mean():,.2f}")
    report.append(f"Median Monthly Sales: ${monthly['Sales'].median():,.2f}")
    report.append(f"Std Dev: ${monthly['Sales'].std():,.2f}")
    report.append(f"Min Monthly Sales: ${monthly['Sales'].min():,.2f}")
    report.append(f"Max Monthly Sales: ${monthly['Sales'].max():,.2f}")
    report.append("")
    
    # Growth analysis
    first_year_sales = monthly[monthly['Month'].dt.year == 2014]['Sales'].sum()
    last_year_sales = monthly[monthly['Month'].dt.year == 2017]['Sales'].sum()
    growth_rate = ((last_year_sales - first_year_sales) / first_year_sales) * 100
    
    report.append("GROWTH ANALYSIS")
    report.append("-"*70)
    report.append(f"2014 Total Sales: ${first_year_sales:,.2f}")
    report.append(f"2017 Total Sales: ${last_year_sales:,.2f}")
    report.append(f"Overall Growth Rate: {growth_rate:.2f}%")
    report.append("")
    
    # Category statistics
    report.append("CATEGORY PERFORMANCE")
    report.append("-"*70)
    for cat in category['Category'].unique():
        cat_sales = category[category['Category'] == cat]['Sales'].sum()
        cat_pct = (cat_sales / category['Sales'].sum()) * 100
        report.append(f"{cat}: ${cat_sales:,.2f} ({cat_pct:.1f}%)")
    report.append("")
    
    # Seasonality insights
    monthly['Month_Num'] = pd.to_datetime(monthly['Month']).dt.month
    monthly_avg = monthly.groupby('Month_Num')['Sales'].mean()
    best_month = monthly_avg.idxmax()
    worst_month = monthly_avg.idxmin()
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    report.append("SEASONALITY INSIGHTS")
    report.append("-"*70)
    report.append(f"Best performing month: {month_names[best_month-1]} (${monthly_avg[best_month]:,.2f} avg)")
    report.append(f"Worst performing month: {month_names[worst_month-1]} (${monthly_avg[worst_month]:,.2f} avg)")
    report.append("")
    
    report.append("="*70)
    
    # Save report
    with open('reports/eda_summary.txt', 'w') as f:
        f.write('\n'.join(report))
    
    print("✓ Saved reports/eda_summary.txt")
    
    # Print to console
    print("\n" + '\n'.join(report))

def main():
    """Main EDA pipeline"""
    print("="*70)
    print("SALES FORECASTING - EXPLORATORY DATA ANALYSIS")
    print("="*70)
    
    # Load data
    daily, monthly, category = load_data()
    
    # Create visualizations
    plot_overall_trends(monthly)
    plot_seasonality_analysis(monthly)
    plot_category_analysis(category)
    
    # Generate report
    generate_statistics_report(monthly, category)
    
    print("\n" + "="*70)
    print("EXPLORATORY DATA ANALYSIS COMPLETE!")
    print("="*70)

if __name__ == "__main__":
    main()
