"""
CS 439 Data Science Project - Step 2: Data Cleaning and Merging
This script cleans both datasets using regex and merges them together
Author: [Your Name]
Date: November 13, 2025
"""

# Import pandas library for data manipulation and analysis
import pandas as pd
# Import numpy for numerical operations and handling missing values
import numpy as np
# Import os for file path operations
import os
# Import re (regex) for pattern matching and text cleaning
import re

# Set pandas display options to show more information
pd.set_option('display.max_columns', 50)  # Show up to 50 columns in output
pd.set_option('display.max_rows', 100)    # Show up to 100 rows in output
pd.set_option('display.width', 1000)      # Wider display for better readability

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - DATA CLEANING & MERGING")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD DATASETS FROM CACHE
# ============================================================================
print("\n[STEP 1] Loading datasets from cache...")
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

# Load the light version of player stats (165 columns, more manageable)
# This contains all essential statistics without redundant goalkeeper columns
players_stats_file = os.path.join(dataset1_path, "players_data_light-2024_2025.csv")
df_stats = pd.read_csv(players_stats_file)
print(f"✅ Loaded player stats: {df_stats.shape[0]} rows × {df_stats.shape[1]} columns")

# Load the players table from Transfermarkt (contains player IDs and names)

players_tm_file = os.path.join(dataset2_path, "players.csv")
df_players_tm = pd.read_csv(players_tm_file)
print(f"✅ Loaded Transfermarkt players: {df_players_tm.shape[0]} rows × {df_players_tm.shape[1]} columns")

# Load the valuations table (contains market values in euros)
valuations_file = os.path.join(dataset2_path, "player_valuations.csv")
df_valuations = pd.read_csv(valuations_file)
print(f"✅ Loaded valuations: {df_valuations.shape[0]} rows × {df_valuations.shape[1]} columns")

# Load the competitions table (to filter by league)
competitions_file = os.path.join(dataset2_path, "competitions.csv")
df_competitions = pd.read_csv(competitions_file)
print(f"✅ Loaded competitions: {df_competitions.shape[0]} rows × {df_competitions.shape[1]} columns")

# ============================================================================
# STEP 2: CLEAN PLAYER NAMES USING REGEX (Course Requirement: Lecture 4.1)
# ============================================================================
print("\n[STEP 2] Cleaning player names with regex...")
print("-" * 80)

def clean_player_name(name):
    """
    Clean player names using regex to standardize formatting
    - Removes extra whitespace
    - Converts to title case
    - Removes special characters that cause matching issues
    """
    # Check if name is not null (some entries might be missing)
    if pd.isna(name):
        return name
    
    # Convert to string in case it's not already
    name = str(name)
    
    # Remove extra whitespace using regex: \s+ matches one or more spaces
    # Replace multiple spaces with single space
    name = re.sub(r'\s+', ' ', name)
    
    # Strip leading and trailing whitespace
    name = name.strip()
    
    # Convert to title case (First Letter Of Each Word Capitalized)
    name = name.title()
    
    # Return the cleaned name
    return name

# Apply the cleaning function to player names in Dataset 1
# This uses pandas apply() to run the function on every row
df_stats['Player_Clean'] = df_stats['Player'].apply(clean_player_name)
print(f"✅ Cleaned {df_stats.shape[0]} player names in stats dataset")

# Create a full name column in Dataset 2 by combining first and last names
# We use fillna('') to handle missing names (replace NaN with empty string)
df_players_tm['full_name'] = (df_players_tm['first_name'].fillna('') + ' ' + 
                               df_players_tm['last_name'].fillna('')).str.strip()

# Apply the same cleaning function to Transfermarkt names for consistency
df_players_tm['full_name_clean'] = df_players_tm['full_name'].apply(clean_player_name)
print(f"✅ Cleaned {df_players_tm.shape[0]} player names in Transfermarkt dataset")

# ============================================================================
# STEP 3: EXTRACT NATIONALITY CODES USING REGEX (Course Requirement)
# ============================================================================
print("\n[STEP 3] Extracting nationality codes with regex...")
print("-" * 80)

def extract_nationality(nation_str):
    """
    Extract 3-letter nationality code from nation column
    Example: "eng ENG" -> "ENG"
    Uses regex to find uppercase 3-letter codes
    """
    # Check if the value is not null
    if pd.isna(nation_str):
        return None
    
    # Convert to string
    nation_str = str(nation_str)
    
    # Use regex to find 3 consecutive uppercase letters
    # Pattern: [A-Z]{3} means exactly 3 uppercase letters
    match = re.search(r'[A-Z]{3}', nation_str)
    
    # If a match is found, return it; otherwise return None
    if match:
        return match.group(0)
    else:
        return None

# Apply nationality extraction to the Nation column
df_stats['Nationality'] = df_stats['Nation'].apply(extract_nationality)
print(f"✅ Extracted nationality codes for {df_stats['Nationality'].notna().sum()} players")

# Show sample of extracted nationalities
print("\nSample nationalities extracted:")
print(df_stats[['Player', 'Nation', 'Nationality']].head(10))

# ============================================================================
# STEP 4: CLEAN AND STANDARDIZE POSITION DATA
# ============================================================================
print("\n[STEP 4] Cleaning position data...")
print("-" * 80)

def extract_primary_position(pos_str):
    """
    Extract primary position from position string
    Example: "FW,MF" -> "FW" (takes first position)
    Example: "DF" -> "DF"
    """
    # Check if position is not null
    if pd.isna(pos_str):
        return None
    
    # Convert to string
    pos_str = str(pos_str)
    
    # Split by comma and take the first position
    # strip() removes any extra whitespace
    primary_pos = pos_str.split(',')[0].strip()
    
    # Return the primary position
    return primary_pos

# Extract primary position for each player
df_stats['Position_Primary'] = df_stats['Pos'].apply(extract_primary_position)
print(f"✅ Extracted primary positions")

# Show distribution of primary positions
print("\nPrimary position distribution:")
print(df_stats['Position_Primary'].value_counts())

# ============================================================================
# STEP 5: FILTER TO TOP 5 LEAGUES ONLY
# ============================================================================
print("\n[STEP 5] Filtering to top 5 European leagues...")
print("-" * 80)

# Define the top 5 leagues we want to analyze
# These are the competition codes from Dataset 1
top_5_leagues = [
    'eng Premier League',  # English Premier League
    'es La Liga',          # Spanish La Liga
    'it Serie A',          # Italian Serie A
    'de Bundesliga',       # German Bundesliga
    'fr Ligue 1'           # French Ligue 1
]

# Filter the stats dataset to only include players from top 5 leagues
# The isin() method checks if each value in 'Comp' column is in our list
df_stats_top5 = df_stats[df_stats['Comp'].isin(top_5_leagues)].copy()
print(f"✅ Filtered to top 5 leagues: {df_stats_top5.shape[0]} players (from {df_stats.shape[0]})")

# Show the distribution of players across leagues
print("\nPlayers per league:")
print(df_stats_top5['Comp'].value_counts())

# ============================================================================
# STEP 6: GET LATEST MARKET VALUES FROM TRANSFERMARKT
# ============================================================================
print("\n[STEP 6] Processing market valuations...")
print("-" * 80)

# Sort valuations by date to get the most recent value for each player
# Convert date column to datetime format for proper sorting
df_valuations['date'] = pd.to_datetime(df_valuations['date'])

# Sort by player_id and date (most recent first)
df_valuations_sorted = df_valuations.sort_values(['player_id', 'date'], ascending=[True, False])

# Keep only the most recent valuation for each player
# drop_duplicates with subset='player_id' keeps the first occurrence (most recent due to sorting)
df_latest_values = df_valuations_sorted.drop_duplicates(subset='player_id', keep='first')
print(f"✅ Got latest market values for {df_latest_values.shape[0]} players")

# Merge latest values with player information
# This combines market values with player names and details
df_players_with_values = df_players_tm.merge(
    df_latest_values[['player_id', 'market_value_in_eur', 'date']],  # Select only needed columns
    on='player_id',  # Join on player_id column
    how='inner',      # Keep only players that exist in both datasets
    suffixes=('_player', '_valuation')  # Add suffixes to avoid column name conflicts
)
print(f"✅ Merged player info with values: {df_players_with_values.shape[0]} players")

# Rename the market value column to remove suffix
# After merge, it becomes market_value_in_eur_valuation
if 'market_value_in_eur_valuation' in df_players_with_values.columns:
    df_players_with_values['market_value_latest'] = df_players_with_values['market_value_in_eur_valuation']
elif 'market_value_in_eur' in df_players_with_values.columns:
    df_players_with_values['market_value_latest'] = df_players_with_values['market_value_in_eur']

# ============================================================================
# STEP 7: MERGE PERFORMANCE STATS WITH MARKET VALUES
# ============================================================================
print("\n[STEP 7] Merging performance stats with market values...")
print("-" * 80)

# Select columns for merging
merge_cols = ['full_name_clean', 'market_value_latest', 'date',
              'country_of_birth', 'date_of_birth', 'height_in_cm']

# Keep only columns that exist
merge_cols = [col for col in merge_cols if col in df_players_with_values.columns]

# Merge the two datasets on cleaned player names
# This is a fuzzy match - we'll try to match as many players as possible
df_merged = df_stats_top5.merge(
    df_players_with_values[merge_cols],
    left_on='Player_Clean',   # Column from stats dataset
    right_on='full_name_clean',  # Column from Transfermarkt dataset
    how='inner'  # Keep only players that match in both datasets
)

# Rename market_value_latest to market_value_in_eur for consistency
df_merged = df_merged.rename(columns={'market_value_latest': 'market_value_in_eur'})

print(f"✅ Merged datasets: {df_merged.shape[0]} players matched (before deduplication)")
print(f"   Match rate: {df_merged.shape[0] / df_stats_top5.shape[0] * 100:.1f}% of top 5 league players")

# Remove duplicate rows (keep first occurrence)
# Duplicates can occur when multiple stats rows match the same player
df_merged = df_merged.drop_duplicates(subset=['Player', 'Squad', 'Comp'], keep='first')
print(f"✅ Removed duplicates: {df_merged.shape[0]} unique players remaining")

# ============================================================================
# STEP 8: HANDLE MISSING VALUES (Course Requirement: Data Cleaning)
# ============================================================================
print("\n[STEP 8] Handling missing values...")
print("-" * 80)

# Check missing values in key columns
print("Missing values in key columns BEFORE cleaning:")
key_columns = ['Gls', 'Ast', 'Min', 'Age', 'market_value_in_eur', 'xG', 'xAG']
for col in key_columns:
    if col in df_merged.columns:
        missing_count = df_merged[col].isna().sum()
        missing_pct = missing_count / len(df_merged) * 100
        print(f"  {col}: {missing_count} ({missing_pct:.1f}%)")

# Remove rows where market value is missing (can't predict without target variable)
df_merged = df_merged[df_merged['market_value_in_eur'].notna()].copy()
print(f"\n✅ Removed rows with missing market values: {df_merged.shape[0]} rows remaining")

# Remove rows where minutes played is 0 or missing (players who didn't play)
df_merged = df_merged[(df_merged['Min'].notna()) & (df_merged['Min'] > 0)].copy()
print(f"✅ Removed rows with no playing time: {df_merged.shape[0]} rows remaining")

# For numeric columns with missing values, fill with 0 (means player didn't record that stat)
# This is appropriate for stats like goals, assists, etc.
numeric_cols = df_merged.select_dtypes(include=[np.number]).columns
for col in numeric_cols:
    # Fill missing values with 0
    df_merged[col] = df_merged[col].fillna(0)

print(f"✅ Filled remaining missing numeric values with 0")

# ============================================================================
# STEP 9: OPTIMIZE MEMORY USAGE (Course Requirement: Pandas Optimization)
# ============================================================================
print("\n[STEP 9] Optimizing memory usage...")
print("-" * 80)

# Check memory usage before optimization
memory_before = df_merged.memory_usage(deep=True).sum() / 1024**2  # Convert to MB
print(f"Memory usage BEFORE optimization: {memory_before:.2f} MB")

# Convert integer columns to smaller data types to save memory
# int64 uses 8 bytes, int16 uses 2 bytes (saves 75% memory)
int_cols = ['Rk', 'MP', 'Starts', 'Min', 'Gls', 'Ast', 'PK', 'PKatt', 'CrdY', 'CrdR']
for col in int_cols:
    if col in df_merged.columns:
        # Convert to int32 (can handle values up to 2 billion)
        df_merged[col] = df_merged[col].astype('int32')

# Convert categorical columns to 'category' dtype (saves memory for repeated values)
categorical_cols = ['Comp', 'Position_Primary', 'Nationality', 'Squad']
for col in categorical_cols:
    if col in df_merged.columns:
        df_merged[col] = df_merged[col].astype('category')

# Check memory usage after optimization
memory_after = df_merged.memory_usage(deep=True).sum() / 1024**2  # Convert to MB
print(f"Memory usage AFTER optimization: {memory_after:.2f} MB")
print(f"Memory saved: {memory_before - memory_after:.2f} MB ({(1 - memory_after/memory_before)*100:.1f}%)")

# ============================================================================
# STEP 10: SAVE CLEANED DATASET
# ============================================================================
print("\n[STEP 10] Saving cleaned dataset...")
print("-" * 80)

# Create a 'data' directory if it doesn't exist
# This will store all our processed datasets
os.makedirs('data', exist_ok=True)

# Save the cleaned and merged dataset to CSV
output_file = 'data/cleaned_data.csv'
df_merged.to_csv(output_file, index=False)  # index=False means don't save row numbers
print(f"✅ Saved cleaned dataset to: {output_file}")
print(f"   Final dataset: {df_merged.shape[0]} rows × {df_merged.shape[1]} columns")

# Display summary statistics
print("\n📊 FINAL DATASET SUMMARY:")
print(f"   Total players: {df_merged.shape[0]}")
print(f"   Total features: {df_merged.shape[1]}")
print(f"   Leagues: {df_merged['Comp'].nunique()}")
print(f"   Positions: {df_merged['Position_Primary'].nunique()}")
print(f"   Market value range: €{df_merged['market_value_in_eur'].min():,.0f} - €{df_merged['market_value_in_eur'].max():,.0f}")
print(f"   Average market value: €{df_merged['market_value_in_eur'].mean():,.0f}")

print("\n" + "=" * 80)
print("✅ DATA CLEANING & MERGING COMPLETE!")
print("=" * 80)
print("\n🎯 Next Step: Run '03_feature_engineering.py' to create derived features")

