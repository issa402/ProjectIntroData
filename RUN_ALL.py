import subprocess
import sys
import time

scripts = [
    '01_data_exploration.py',
    '02_data_cleaning.py',
    '03_feature_engineering.py',
    '04_exploratory_analysis.py',
    '05_pca_analysis.py',
    '06_regression_models.py',
    '07_results_analysis.py'
]

print("CS 439 DATA SCIENCE PROJECT - RUNNING ALL ANALYSIS SCRIPTS")
print(f"\nTotal scripts to run: {len(scripts)}")

total_start_time = time.time()
results = []

for i, script in enumerate(scripts, 1):
    print(f"\n[{i}/{len(scripts)}] Running: {script}")

    script_start_time = time.time()

    try:
        result = subprocess.run(
            [sys.executable, script],
            check=True,
            capture_output=False
        )

        script_time = time.time() - script_start_time

        results.append({
            'script': script,
            'status': 'SUCCESS',
            'time': script_time
        })

        print(f"\n{script} completed successfully in {script_time:.1f} seconds")

    except subprocess.CalledProcessError as e:
        script_time = time.time() - script_start_time

        results.append({
            'script': script,
            'status': 'FAILED',
            'time': script_time
        })

        print(f"\n{script} FAILED after {script_time:.1f} seconds")
        print(f"Error: {e}")

        response = input("\nContinue with remaining scripts? (y/n): ")
        if response.lower() != 'y':
            print("\nExecution stopped by user")
            break

total_time = time.time() - total_start_time

print("\nEXECUTION SUMMARY")

for result in results:
    print(f"{result['status']} {result['script']} ({result['time']:.1f}s)")

print(f"\nTotal execution time: {total_time:.1f} seconds ({total_time/60:.1f} minutes)")

num_success = sum(1 for r in results if 'SUCCESS' in r['status'])
num_failed = sum(1 for r in results if 'FAILED' in r['status'])

print(f"\nResults: {num_success} succeeded, {num_failed} failed out of {len(results)} scripts")

if num_failed == 0:
    print("\nALL SCRIPTS COMPLETED SUCCESSFULLY!")
    print("\nCheck these folders for results:")
    print("   - data/ : All processed datasets and analysis results")
    print("   - visualizations/ : All plots and charts (15 total)")
    print("\nKey files to review:")
    print("   - data/FINAL_SUMMARY_REPORT.txt : Complete project summary")
    print("   - data/undervalued_players.csv : Top undervalued players")
    print("   - data/model_comparison.csv : Model performance comparison")
else:
    print(f"\n{num_failed} script(s) failed. Please check error messages above.")
    print("   Fix the errors and run RUN_ALL.py again, or run individual scripts.")

