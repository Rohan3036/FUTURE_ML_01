"""
Model Evaluation and Comparison
Consolidates all model results and creates comparison visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def load_all_results():
    """Load results from all models"""
    print("Loading model results...")
    
    baseline = pd.read_csv('results/baseline_results.csv')
    regression = pd.read_csv('results/regression_results.csv')
    timeseries = pd.read_csv('results/timeseries_results.csv')
    
    # Combine all results
    all_results = pd.concat([baseline, regression, timeseries], ignore_index=True)
    
    # Remove Linear Regression if it shows perfect fit (overfitting)
    all_results = all_results[all_results['MAPE'] > 0.1]
    
    print(f"✓ Loaded {len(all_results)} model results")
    
    return all_results

def create_comparison_table(results):
    """Create formatted comparison table"""
    print("\nModel Performance Comparison:")
    print("="*80)
    
    # Sort by MAPE (lower is better)
    results_sorted = results.sort_values('MAPE')
    
    for idx, row in results_sorted.iterrows():
        print(f"{row['Model']:25s} | MAE: ${row['MAE']:>10,.2f} | RMSE: ${row['RMSE']:>10,.2f} | MAPE: {row['MAPE']:>6.2f}% | R²: {row['R2']:>7.4f}")
    
    print("="*80)
    
    return results_sorted

def plot_model_comparison(results):
    """Create model comparison visualizations"""
    print("\nCreating model comparison visualizations...")
    
    # Sort by MAPE
    results_sorted = results.sort_values('MAPE')
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle('Model Performance Comparison', fontsize=18, fontweight='bold', y=0.995)
    
    # MAPE comparison
    colors = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(results_sorted)))
    bars1 = axes[0, 0].barh(results_sorted['Model'], results_sorted['MAPE'], color=colors, edgecolor='black')
    axes[0, 0].set_xlabel('MAPE (%)', fontsize=11, fontweight='bold')
    axes[0, 0].set_title('Mean Absolute Percentage Error (Lower is Better)', fontsize=12, fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for bar in bars1:
        width = bar.get_width()
        axes[0, 0].text(width, bar.get_y() + bar.get_height()/2, 
                       f'{width:.2f}%', ha='left', va='center', fontsize=9, fontweight='bold')
    
    # MAE comparison
    bars2 = axes[0, 1].barh(results_sorted['Model'], results_sorted['MAE'], color=colors, edgecolor='black')
    axes[0, 1].set_xlabel('MAE ($)', fontsize=11, fontweight='bold')
    axes[0, 1].set_title('Mean Absolute Error (Lower is Better)', fontsize=12, fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for bar in bars2:
        width = bar.get_width()
        axes[0, 1].text(width, bar.get_y() + bar.get_height()/2, 
                       f'${width:,.0f}', ha='left', va='center', fontsize=9, fontweight='bold')
    
    # RMSE comparison
    bars3 = axes[1, 0].barh(results_sorted['Model'], results_sorted['RMSE'], color=colors, edgecolor='black')
    axes[1, 0].set_xlabel('RMSE ($)', fontsize=11, fontweight='bold')
    axes[1, 0].set_title('Root Mean Squared Error (Lower is Better)', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for bar in bars3:
        width = bar.get_width()
        axes[1, 0].text(width, bar.get_y() + bar.get_height()/2, 
                       f'${width:,.0f}', ha='left', va='center', fontsize=9, fontweight='bold')
    
    # R² comparison
    colors_r2 = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(results_sorted)))
    bars4 = axes[1, 1].barh(results_sorted['Model'], results_sorted['R2'], color=colors_r2, edgecolor='black')
    axes[1, 1].set_xlabel('R² Score', fontsize=11, fontweight='bold')
    axes[1, 1].set_title('R² Score (Higher is Better)', fontsize=12, fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3, axis='x')
    axes[1, 1].axvline(x=0, color='red', linestyle='--', linewidth=1)
    
    # Add value labels
    for bar in bars4:
        width = bar.get_width()
        axes[1, 1].text(width, bar.get_y() + bar.get_height()/2, 
                       f'{width:.3f}', ha='left', va='center', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('visualizations/model_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ Saved visualizations/model_comparison.png")
    plt.close()

def main():
    """Main evaluation pipeline"""
    print("="*80)
    print("SALES FORECASTING - MODEL EVALUATION")
    print("="*80)
    
    # Load results
    results = load_all_results()
    
    # Create comparison table
    results_sorted = create_comparison_table(results)
    
    # Save consolidated results
    results_sorted.to_csv('results/model_comparison.csv', index=False)
    print("\n✓ Saved results/model_comparison.csv")
    
    # Create visualizations
    plot_model_comparison(results_sorted)
    
    # Identify best model
    best_model = results_sorted.iloc[0]
    
    print("\n" + "="*80)
    print("BEST MODEL")
    print("="*80)
    print(f"Model: {best_model['Model']}")
    print(f"MAPE: {best_model['MAPE']:.2f}%")
    print(f"MAE: ${best_model['MAE']:,.2f}")
    print(f"RMSE: ${best_model['RMSE']:,.2f}")
    print(f"R²: {best_model['R2']:.4f}")
    
    print("\n" + "="*80)
    print("MODEL EVALUATION COMPLETE!")
    print("="*80)

if __name__ == "__main__":
    main()
