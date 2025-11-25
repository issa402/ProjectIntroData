"""
CS 439 Data Science Project - Master Script
This script runs all analysis steps in sequence
Author: [Your Name]
Date: November 13, 2025

USAGE:
    python RUN_ALL.py

This will execute all 7 analysis scripts in order:
1. Data Exploration
2. Data Cleaning
3. Feature Engineering
4. Exploratory Analysis
5. PCA Analysis
6. Regression Models
7. Results Analysis
"""

# Import subprocess to run other Python scripts
import subprocess
# Import sys for system operations
import sys
# Import time to track execution time
import time

# List of scripts to run in order
scripts = [
    '01_data_exploration.py',
    '02_data_cleaning.py',
    '03_feature_engineering.py',
    '04_exploratory_analysis.py',
    '05_pca_analysis.py',
    '06_regression_models.py',
    '07_results_analysis.py'
]

# Print header
print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - RUNNING ALL ANALYSIS SCRIPTS")
print("=" * 80)
print(f"\nTotal scripts to run: {len(scripts)}")
print("Estimated total time: 10-15 minutes")
print("\n" + "=" * 80)

# Track total execution time
total_start_time = time.time()

# Track success/failure for each script
results = []

# Run each script in sequence
for i, script in enumerate(scripts, 1):
    print(f"\n{'='*80}")
    print(f"[{i}/{len(scripts)}] Running: {script}")
    print(f"{'='*80}\n")
    
    # Record start time for this script
    script_start_time = time.time()
    
    try:
        # Run the script using subprocess
        # check=True raises an exception if the script fails
        # capture_output=False allows us to see the output in real-time
        result = subprocess.run(
            [sys.executable, script],  # sys.executable = path to Python interpreter
            check=True,  # Raise exception if script fails
            capture_output=False  # Show output in real-time
        )
        
        # Calculate execution time for this script
        script_time = time.time() - script_start_time
        
        # Record success
        results.append({
            'script': script,
            'status': '✅ SUCCESS',
            'time': script_time
        })
        
        print(f"\n✅ {script} completed successfully in {script_time:.1f} seconds")
        
    except subprocess.CalledProcessError as e:
        # Script failed
        script_time = time.time() - script_start_time
        
        results.append({
            'script': script,
            'status': '❌ FAILED',
            'time': script_time
        })
        
        print(f"\n❌ {script} FAILED after {script_time:.1f} seconds")
        print(f"Error: {e}")
        
        # Ask user if they want to continue
        response = input("\nContinue with remaining scripts? (y/n): ")
        if response.lower() != 'y':
            print("\n⚠️  Execution stopped by user")
            break

# Calculate total execution time
total_time = time.time() - total_start_time

# Print summary
print("\n" + "=" * 80)
print("EXECUTION SUMMARY")
print("=" * 80)

for result in results:
    print(f"{result['status']} {result['script']} ({result['time']:.1f}s)")

print(f"\nTotal execution time: {total_time:.1f} seconds ({total_time/60:.1f} minutes)")

# Count successes and failures
num_success = sum(1 for r in results if '✅' in r['status'])
num_failed = sum(1 for r in results if '❌' in r['status'])

print(f"\nResults: {num_success} succeeded, {num_failed} failed out of {len(results)} scripts")

if num_failed == 0:
    print("\n🎉 ALL SCRIPTS COMPLETED SUCCESSFULLY!")
    print("\n📁 Check these folders for results:")
    print("   - data/ : All processed datasets and analysis results")
    print("   - visualizations/ : All plots and charts (15 total)")
    print("\n📄 Key files to review:")
    print("   - data/FINAL_SUMMARY_REPORT.txt : Complete project summary")
    print("   - data/undervalued_players.csv : Top undervalued players")
    print("   - data/model_comparison.csv : Model performance comparison")
    print("\n🎯 Next steps:")
    print("   1. Read FINAL_SUMMARY_REPORT.txt")
    print("   2. Review all visualizations")
    print("   3. Write your final report using these results")
    print("   4. Create demo video")
else:
    print(f"\n⚠️  {num_failed} script(s) failed. Please check error messages above.")
    print("   Fix the errors and run RUN_ALL.py again, or run individual scripts.")

print("\n" + "=" * 80)

