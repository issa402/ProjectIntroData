import pandas as pd
import os
from datetime import datetime

print("=" * 80)
print("VERIFYING DATA SOURCE - IS THIS FROM YOUR WINDOWS SYSTEM?")
print("=" * 80)

# 1. Check dataset paths
print("\n1. DATASET PATHS FILE:")
print("-" * 80)
with open('dataset_paths.txt', 'r') as f:
    content = f.read()
    print(content)
    if "C:\\Users\\isjim" in content:
        print("✅ CONFIRMED: Using Windows paths (C:\\Users\\isjim)")
    else:
        print("❌ WARNING: Not using Windows paths!")

# 2. Check if source files exist
print("\n2. CHECKING SOURCE FILES ON YOUR WINDOWS SYSTEM:")
print("-" * 80)
path1 = r"C:\Users\isjim\.cache\kagglehub\datasets\hubertsidorowicz\football-players-stats-2024-2025\versions\43\players_data-2024_2025.csv"
path2 = r"C:\Users\isjim\.cache\kagglehub\datasets\davidcariboo\player-scores\versions\602\players.csv"
path3 = r"C:\Users\isjim\.cache\kagglehub\datasets\davidcariboo\player-scores\versions\602\player_valuations.csv"

print(f"Dataset 1 (player stats): {os.path.exists(path1)}")
print(f"Dataset 2 (player info): {os.path.exists(path2)}")
print(f"Dataset 3 (valuations): {os.path.exists(path3)}")

if os.path.exists(path1):
    mod_time = os.path.getmtime(path1)
    print(f"\n✅ Dataset 1 downloaded on: {datetime.fromtimestamp(mod_time)}")

# 3. Check cleaned_data.csv
print("\n3. CHECKING CLEANED_DATA.CSV:")
print("-" * 80)
df = pd.read_csv('data/cleaned_data.csv')
print(f"Total players: {len(df)}")
print(f"Total columns: {len(df.columns)}")

# Check file timestamp
if os.path.exists('data/cleaned_data.csv'):
    mod_time = os.path.getmtime('data/cleaned_data.csv')
    print(f"File created/modified: {datetime.fromtimestamp(mod_time)}")

# 4. Sample data
print("\n4. SAMPLE PLAYERS FROM YOUR DATA:")
print("-" * 80)
print(df[['Player', 'Squad', 'Comp', 'Age', 'Gls', 'Ast']].head(20).to_string(index=False))

# 5. Check for duplicates
print("\n5. DUPLICATE CHECK:")
print("-" * 80)
print(f"Total rows: {len(df)}")
print(f"Unique players: {df['Player'].nunique()}")
duplicates = len(df) - df['Player'].nunique()
if duplicates == 0:
    print("✅ NO DUPLICATES!")
else:
    print(f"⚠️ {duplicates} duplicate player names (may be same player on different teams)")

# 6. Check predictions
print("\n6. CHECKING PREDICTIONS.CSV:")
print("-" * 80)
df_pred = pd.read_csv('data/predictions.csv')
print(f"Total predictions: {len(df_pred)}")
print(f"Columns: {list(df_pred.columns)}")
print("\nSample predictions:")
print(df_pred[['Player', 'Actual_Value', 'Predicted_Value']].head(10).to_string(index=False))

# 7. Check undervalued players
print("\n7. CHECKING UNDERVALUED_PLAYERS.CSV:")
print("-" * 80)
df_under = pd.read_csv('data/undervalued_players.csv')
print(f"Total undervalued players: {len(df_under)}")
print(f"Columns: {list(df_under.columns)}")
print("\nTop 10 undervalued:")
print(df_under[['Player', 'Squad', 'Actual_Value_M', 'Predicted_Value_M', 'Difference_M']].head(10).to_string(index=False))

print("\n" + "=" * 80)
print("VERIFICATION COMPLETE!")
print("=" * 80)

