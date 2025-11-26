"""
CS 439 Data Science Project - Step 1: Data Exploration
This script loads and explores both datasets to understand their structure
Author: [Your Name]
Date: November 13, 2025
"""

# Import pandas library for data manipulation
import pandas as pd
# Import numpy for numerical operations
import numpy as np
# Import os for file path operations
import os

# Set pandas display options to show more rows and columns
pd.set_option('display.max_columns', 50)  # Show up to 50 columns
pd.set_option('display.max_rows', 100)    # Show up to 100 rows
pd.set_option('display.width', 1000)      # Wider display for better readability

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - DATA EXPLORATION")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD DATASET 1 (Player Performance Stats from FBref)
# ============================================================================
print("\n[STEP 1] Loading Dataset 1: Player Performance Stats (2024-2025)")
print("-" * 80)

# Try to load dataset paths from file (created by download_datasets.py)
# This makes the script work on any machine (Windows, Mac, Linux)

try:
    with open('dataset_paths.txt', 'r') as f:
        lines = f.readlines()
        dataset1_path = lines[0].split('=')[1].strip()
        dataset2_path = lines[1].split('=')[1].strip()
    print(f"✅ Loaded dataset paths from dataset_paths.txt")
except FileNotFoundError:
    print("❌ ERROR: dataset_paths.txt not found!")
    print("   Please run: python download_datasets.py")
    print("   This will download the datasets and create the paths file.")
    exit(1)

# Load the full dataset with 250+ columns
# This contains detailed statistics for every player in top 5 European leagues
players_full_path = os.path.join(dataset1_path, "players_data-2024_2025.csv")
df_players_full = pd.read_csv(players_full_path)

# Load the light version (streamlined with key stats only)
players_light_path = os.path.join(dataset1_path, "players_data_light-2024_2025.csv")
df_players_light = pd.read_csv(players_light_path)

# Display basic information about the full dataset
print(f"✅ Loaded full dataset: {df_players_full.shape[0]} rows × {df_players_full.shape[1]} columns")
print(f"✅ Loaded light dataset: {df_players_light.shape[0]} rows × {df_players_light.shape[1]} columns")

# Show the first few rows to understand the data structure
print("\n📊 First 5 rows of player data:")
print(df_players_light.head())

# Show column names to understand what statistics are available
print("\n📋 Available columns in light dataset:")
print(df_players_light.columns.tolist())

# Check for missing values in key columns
print("\n🔍 Missing values in key columns:")
missing_counts = df_players_light.isnull().sum()
# Only show columns with missing values
missing_cols = missing_counts[missing_counts > 0]
if len(missing_cols) > 0:
    print(missing_cols)
else:
    print("No missing values found!")

# Show unique leagues in the dataset
print("\n🏆 Leagues in dataset:")
if 'Comp' in df_players_light.columns:
    print(df_players_light['Comp'].value_counts())

# Show unique positions in the dataset
print("\n⚽ Positions in dataset:")
if 'Pos' in df_players_light.columns:
    print(df_players_light['Pos'].value_counts())

# ============================================================================
# STEP 2: LOAD DATASET 2 (Transfermarkt Market Values)
# ============================================================================
print("\n" + "=" * 80)
print("[STEP 2] Loading Dataset 2: Transfermarkt Market Values")
print("-" * 80)

# dataset2_path was already loaded from dataset_paths.txt above (line 36)
# No need to redefine it here

# Load the players table (contains player names, IDs, positions)
players_tm_path = os.path.join(dataset2_path, "players.csv")
df_players_tm = pd.read_csv(players_tm_path)
print(f"✅ Loaded players table: {df_players_tm.shape[0]} rows × {df_players_tm.shape[1]} columns")

# Load the player valuations table (contains market values over time)
valuations_path = os.path.join(dataset2_path, "player_valuations.csv")
df_valuations = pd.read_csv(valuations_path)
print(f"✅ Loaded valuations table: {df_valuations.shape[0]} rows × {df_valuations.shape[1]} columns")

# Load the competitions table (to filter by league)
competitions_path = os.path.join(dataset2_path, "competitions.csv")
df_competitions = pd.read_csv(competitions_path)
print(f"✅ Loaded competitions table: {df_competitions.shape[0]} rows × {df_competitions.shape[1]} columns")

# Load the clubs table (to link players to clubs)
clubs_path = os.path.join(dataset2_path, "clubs.csv")
df_clubs = pd.read_csv(clubs_path)
print(f"✅ Loaded clubs table: {df_clubs.shape[0]} rows × {df_clubs.shape[1]} columns")

# Show first few rows of valuations data
print("\n📊 First 5 rows of player valuations:")
print(df_valuations.head())

# Show columns in valuations table
print("\n📋 Columns in valuations table:")
print(df_valuations.columns.tolist())

# Show columns in players table
print("\n📋 Columns in players table:")
print(df_players_tm.columns.tolist())

# Show available competitions
print("\n🏆 Available competitions:")
print(df_competitions[['competition_id', 'name', 'country_name']].head(20))

# ============================================================================
# STEP 3: SUMMARY STATISTICS
# ============================================================================
print("\n" + "=" * 80)
print("[STEP 3] Summary Statistics")
print("-" * 80)

# Calculate summary statistics for key performance metrics
print("\n📈 Summary statistics for goals and assists:")
if 'Gls' in df_players_light.columns and 'Ast' in df_players_light.columns:
    print(df_players_light[['Gls', 'Ast', 'Min']].describe())

# Calculate summary statistics for market values
print("\n💰 Summary statistics for market values:")
if 'market_value_in_eur' in df_valuations.columns:
    print(df_valuations['market_value_in_eur'].describe())

print("\n" + "=" * 80)
print("✅ DATA EXPLORATION COMPLETE!")
print("=" * 80)
print("\n🎯 Next Steps:")
print("   1. Run '02_data_cleaning.py' to clean and merge datasets")
print("   2. Filter to top 5 leagues only")
print("   3. Handle missing values")
print("   4. Merge performance stats with market values")

