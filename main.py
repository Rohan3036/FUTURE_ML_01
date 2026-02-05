"""
Main Pipeline - Sales Forecasting System
Orchestrates the entire forecasting workflow
"""

import os
import sys
from datetime import datetime

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*80)
    print(text.center(80))
    print("="*80 + "\n")

def run_step(step_name, script_path):
    """Run a pipeline step"""
    print(f"\n{'='*80}")
    print(f"STEP: {step_name}")
    print(f"{'='*80}\n")
    
    try:
        # Run the script as a separate process
        import subprocess
        result = subprocess.run([sys.executable, script_path], capture_output=False, check=True)
        
        print(f"\n✅ {step_name} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ {step_name} failed with exit code {e.returncode}")
        return False
    except Exception as e:
        print(f"\n❌ {step_name} failed: {str(e)}")
        return False

def main():
    """Main pipeline execution"""
    start_time = datetime.now()
    
    print_header("SALES FORECASTING SYSTEM - COMPLETE PIPELINE")
    print(f"Started at: {start_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Pipeline steps
    steps = [
        ("Data Preparation", "data_preparation.py"),
        ("Exploratory Data Analysis", "eda_analysis.py"),
        ("Feature Engineering", "feature_engineering.py"),
        ("Baseline Models", "models/baseline_model.py"),
        ("Regression Models", "models/regression_model.py"),
        ("Time Series Models", "models/timeseries_model.py"),
        ("Model Evaluation", "model_evaluation.py"),
        ("Create Visualizations", "create_visualizations.py"),
    ]
    
    results = []
    
    for step_name, script_path in steps:
        success = run_step(step_name, script_path)
        results.append((step_name, success))
        
        if not success:
            print(f"\n⚠️  Pipeline stopped at: {step_name}")
            print("Fix the error and run again, or run individual scripts.")
            break
    
    # Summary
    end_time = datetime.now()
    duration = end_time - start_time
    
    print_header("PIPELINE EXECUTION SUMMARY")
    
    print("Step Results:")
    print("-" * 80)
    for step_name, success in results:
        status = "✅ SUCCESS" if success else "❌ FAILED"
        print(f"{step_name:40s} {status}")
    
    print("\n" + "-" * 80)
    print(f"\nTotal Steps: {len(results)}")
    print(f"Successful: {sum(1 for _, s in results if s)}")
    print(f"Failed: {sum(1 for _, s in results if not s)}")
    print(f"\nTotal Duration: {duration}")
    print(f"Completed at: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    if all(success for _, success in results):
        print("\n" + "="*80)
        print("🎉 ALL STEPS COMPLETED SUCCESSFULLY! 🎉".center(80))
        print("="*80)
        print("\nGenerated Outputs:")
        print("  📁 data/ - Processed datasets")
        print("  📊 visualizations/ - All charts and plots")
        print("  📈 results/ - Model results and forecasts")
        print("  📄 business_report.md - Executive summary")
        print("\nNext Steps:")
        print("  1. Review business_report.md for insights")
        print("  2. Check visualizations/ folder for charts")
        print("  3. Use results/future_forecast.csv for planning")
        print("="*80)
    else:
        print("\n⚠️  Some steps failed. Please check the errors above.")

if __name__ == "__main__":
    main()
