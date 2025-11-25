"""
CS 439 Data Science Project - Step 3: Feature Engineering
This script creates derived features from raw statistics
Author: [Your Name]
Date: November 13, 2025
"""

# Import pandas library for data manipulation
import pandas as pd
# Import numpy for numerical operations
import numpy as np
# Import os for file operations
import os

# Set pandas display options
pd.set_option('display.max_columns', 50)
pd.set_option('display.max_rows', 100)

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - FEATURE ENGINEERING")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD CLEANED DATA
# ============================================================================
print("\n[STEP 1] Loading cleaned dataset...")
print("-" * 80)

# Load the cleaned dataset we created in the previous step
# This file contains merged performance stats and market values
df = pd.read_csv('data/cleaned_data.csv')
print(f"✅ Loaded cleaned data: {df.shape[0]} rows × {df.shape[1]} columns")

# Display first few rows to verify data loaded correctly
print("\nFirst 5 rows:")
print(df[['Player', 'Comp', 'Position_Primary', 'Gls', 'Ast', 'Min', 'market_value_in_eur']].head())

# ============================================================================
# STEP 2: CREATE EFFICIENCY METRICS (Course Requirement: Feature Engineering)
# ============================================================================
print("\n[STEP 2] Creating efficiency metrics...")
print("-" * 80)

# Calculate 90s (number of full 90-minute matches played)
# This normalizes statistics to "per match" basis
# Formula: Total minutes played / 90
df['90s'] = df['Min'] / 90.0
print(f"✅ Created '90s' feature (full matches played)")

# Create Goals per 90 minutes
# This shows how many goals a player scores per full match
# Formula: Total goals / (Minutes played / 90)
# We add a small value (0.01) to avoid division by zero
df['Goals_per_90'] = df['Gls'] / (df['90s'] + 0.01)
print(f"✅ Created 'Goals_per_90' feature")

# Create Assists per 90 minutes
# This shows how many assists a player makes per full match
df['Assists_per_90'] = df['Ast'] / (df['90s'] + 0.01)
print(f"✅ Created 'Assists_per_90' feature")

# Create Goal Contributions per 90 (Goals + Assists per 90)
# This is a key metric for attacking players
df['Goal_Contributions_per_90'] = df['Goals_per_90'] + df['Assists_per_90']
print(f"✅ Created 'Goal_Contributions_per_90' feature")

# Create Expected Goals (xG) per 90 minutes
# xG measures the quality of chances a player gets
# Higher xG per 90 means player gets into better scoring positions
if 'xG' in df.columns:
    df['xG_per_90'] = df['xG'] / (df['90s'] + 0.01)
    print(f"✅ Created 'xG_per_90' feature")

# Create Expected Assists (xAG) per 90 minutes
# xAG measures the quality of chances a player creates for teammates
if 'xAG' in df.columns:
    df['xAG_per_90'] = df['xAG'] / (df['90s'] + 0.01)
    print(f"✅ Created 'xAG_per_90' feature")

# Create Shots per 90 minutes
# Shows how often a player attempts shots
if 'Sh' in df.columns:
    df['Shots_per_90'] = df['Sh'] / (df['90s'] + 0.01)
    print(f"✅ Created 'Shots_per_90' feature")

# Create Shot Accuracy (Shots on Target / Total Shots)
# Measures shooting accuracy (0 to 1, where 1 = 100% accuracy)
if 'SoT' in df.columns and 'Sh' in df.columns:
    df['Shot_Accuracy'] = df['SoT'] / (df['Sh'] + 0.01)
    # Cap at 1.0 (100%) in case of data errors
    df['Shot_Accuracy'] = df['Shot_Accuracy'].clip(upper=1.0)
    print(f"✅ Created 'Shot_Accuracy' feature")

# Create Pass Completion Rate
# Measures passing accuracy (0 to 1, where 1 = 100% completion)
if 'Cmp' in df.columns and 'Att' in df.columns:
    df['Pass_Completion_Rate'] = df['Cmp'] / (df['Att'] + 0.01)
    df['Pass_Completion_Rate'] = df['Pass_Completion_Rate'].clip(upper=1.0)
    print(f"✅ Created 'Pass_Completion_Rate' feature")

# Create Tackles per 90 (defensive metric)
if 'Tkl' in df.columns:
    df['Tackles_per_90'] = df['Tkl'] / (df['90s'] + 0.01)
    print(f"✅ Created 'Tackles_per_90' feature")

# Create Interceptions per 90 (defensive metric)
if 'Int' in df.columns:
    df['Interceptions_per_90'] = df['Int'] / (df['90s'] + 0.01)
    print(f"✅ Created 'Interceptions_per_90' feature")

# ============================================================================
# STEP 3: CREATE AGE-BASED FEATURES
# ============================================================================
print("\n[STEP 3] Creating age-based features...")
print("-" * 80)

# Create Age Groups (categorical feature)
# Football players typically peak between 26-29 years old
# Young: Under 23 (developing players)
# Prime: 23-29 (peak performance years)
# Veteran: 30+ (experienced but declining physically)
def categorize_age(age):
    """
    Categorize player age into groups
    """
    if pd.isna(age):
        return 'Unknown'
    elif age < 23:
        return 'Young'
    elif age <= 29:
        return 'Prime'
    else:
        return 'Veteran'

# Apply age categorization
df['Age_Group'] = df['Age'].apply(categorize_age)
print(f"✅ Created 'Age_Group' feature")

# Show distribution of age groups
print("\nAge group distribution:")
print(df['Age_Group'].value_counts())

# Create Age Squared (for polynomial regression)
# Age has a non-linear effect on value (peaks around 26-28)
# Age squared helps capture this quadratic relationship
df['Age_Squared'] = df['Age'] ** 2
print(f"✅ Created 'Age_Squared' feature for polynomial regression")

# ============================================================================
# STEP 4: CREATE LEAGUE DUMMY VARIABLES (One-Hot Encoding)
# ============================================================================
print("\n[STEP 4] Creating league dummy variables...")
print("-" * 80)

# One-hot encode the league (Comp column)
# This creates binary columns: is_Premier_League, is_La_Liga, etc.
# Each column is 1 if player is in that league, 0 otherwise
league_dummies = pd.get_dummies(df['Comp'], prefix='League')
print(f"✅ Created {league_dummies.shape[1]} league dummy variables:")
print(f"   {list(league_dummies.columns)}")

# Add league dummies to the main dataframe
# concat combines dataframes horizontally (axis=1 means add columns)
df = pd.concat([df, league_dummies], axis=1)

# ============================================================================
# STEP 5: CREATE POSITION DUMMY VARIABLES (One-Hot Encoding)
# ============================================================================
print("\n[STEP 5] Creating position dummy variables...")
print("-" * 80)

# One-hot encode the primary position
# Creates binary columns: Position_FW, Position_MF, Position_DF, Position_GK
position_dummies = pd.get_dummies(df['Position_Primary'], prefix='Position')
print(f"✅ Created {position_dummies.shape[1]} position dummy variables:")
print(f"   {list(position_dummies.columns)}")

# Add position dummies to the main dataframe
df = pd.concat([df, position_dummies], axis=1)

# ============================================================================
# STEP 6: CREATE INTERACTION FEATURES
# ============================================================================
print("\n[STEP 6] Creating interaction features...")
print("-" * 80)

# Create Age × Goals interaction
# Younger players scoring many goals are more valuable (higher potential)
df['Age_x_Goals'] = df['Age'] * df['Gls']
print(f"✅ Created 'Age_x_Goals' interaction feature")

# Create Minutes × Goals per 90 interaction
# Players who maintain high scoring rate over many minutes are more valuable
df['Minutes_x_Goals_per_90'] = df['Min'] * df['Goals_per_90']
print(f"✅ Created 'Minutes_x_Goals_per_90' interaction feature")

# ============================================================================
# STEP 7: CREATE VALUE-BASED FEATURES (TARGET TRANSFORMATIONS)
# ============================================================================
print("\n[STEP 7] Creating value-based features...")
print("-" * 80)

# Create log-transformed market value
# Market values are right-skewed (few very expensive players, many cheap ones)
# Log transformation makes the distribution more normal
# This helps linear regression perform better
df['Log_Market_Value'] = np.log1p(df['market_value_in_eur'])
# log1p = log(1 + x) to handle zero values safely
print(f"✅ Created 'Log_Market_Value' feature (log-transformed target)")

# Create value per goal (for players who scored)
# Shows how much each goal "costs" in market value
# Higher value = more expensive per goal
df['Value_per_Goal'] = df['market_value_in_eur'] / (df['Gls'] + 1)
# Add 1 to avoid division by zero
print(f"✅ Created 'Value_per_Goal' feature")

# ============================================================================
# STEP 8: HANDLE INFINITE AND EXTREME VALUES
# ============================================================================
print("\n[STEP 8] Handling infinite and extreme values...")
print("-" * 80)

# Replace infinite values with NaN
# Infinite values can occur from division operations
df = df.replace([np.inf, -np.inf], np.nan)

# Count infinite values that were replaced
inf_count = df.isna().sum().sum() - df.isna().sum().sum()
print(f"✅ Replaced infinite values with NaN")

# Fill any remaining NaN values in engineered features with 0
# This is safe because NaN in derived features usually means "not applicable"
engineered_features = [
    'Goals_per_90', 'Assists_per_90', 'Goal_Contributions_per_90',
    'xG_per_90', 'xAG_per_90', 'Shots_per_90', 'Shot_Accuracy',
    'Pass_Completion_Rate', 'Tackles_per_90', 'Interceptions_per_90',
    'Value_per_Goal'
]

for feature in engineered_features:
    if feature in df.columns:
        df[feature] = df[feature].fillna(0)

print(f"✅ Filled NaN values in engineered features with 0")

# Cap extreme values at 99th percentile to prevent outliers from skewing models
# Outliers can have disproportionate influence on regression
for feature in engineered_features:
    if feature in df.columns:
        # Calculate 99th percentile
        p99 = df[feature].quantile(0.99)
        # Cap values above 99th percentile
        df[feature] = df[feature].clip(upper=p99)

print(f"✅ Capped extreme values at 99th percentile")

# ============================================================================
# STEP 9: SELECT FINAL FEATURE SET
# ============================================================================
print("\n[STEP 9] Selecting final feature set...")
print("-" * 80)

# Define the features we'll use for modeling
# These include both raw stats and engineered features
feature_columns = [
    # Player identifiers
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age_Group',

    # Raw statistics
    'Age', 'Min', 'MP', 'Starts', 'Gls', 'Ast', 'xG', 'xAG',

    # Engineered efficiency metrics
    '90s', 'Goals_per_90', 'Assists_per_90', 'Goal_Contributions_per_90',
    'xG_per_90', 'xAG_per_90', 'Shots_per_90', 'Shot_Accuracy',
    'Pass_Completion_Rate', 'Tackles_per_90', 'Interceptions_per_90',

    # Age features
    'Age_Squared',

    # Interaction features
    'Age_x_Goals', 'Minutes_x_Goals_per_90',

    # Value features
    'market_value_in_eur', 'Log_Market_Value', 'Value_per_Goal'
]

# Add league dummies to feature list
feature_columns.extend(league_dummies.columns.tolist())

# Add position dummies to feature list
feature_columns.extend(position_dummies.columns.tolist())

# Keep only columns that exist in the dataframe
feature_columns = [col for col in feature_columns if col in df.columns]

# Create final feature dataframe
df_features = df[feature_columns].copy()

print(f"✅ Selected {len(feature_columns)} features for modeling")

# ============================================================================
# STEP 10: SAVE ENGINEERED FEATURES
# ============================================================================
print("\n[STEP 10] Saving engineered features...")
print("-" * 80)

# Save the feature-engineered dataset
output_file = 'data/engineered_features.csv'
df_features.to_csv(output_file, index=False)
print(f"✅ Saved engineered features to: {output_file}")
print(f"   Final dataset: {df_features.shape[0]} rows × {df_features.shape[1]} columns")

# Display summary of key engineered features
print("\n📊 ENGINEERED FEATURES SUMMARY:")
print(f"   Total features: {df_features.shape[1]}")
print(f"   Efficiency metrics: 11")
print(f"   League dummies: {len(league_dummies.columns)}")
print(f"   Position dummies: {len(position_dummies.columns)}")
print(f"   Age features: 2")
print(f"   Interaction features: 2")

# Show statistics for key engineered features
print("\n📈 Key Feature Statistics:")
key_features = ['Goals_per_90', 'Assists_per_90', 'Goal_Contributions_per_90',
                'Shot_Accuracy', 'Pass_Completion_Rate']
for feature in key_features:
    if feature in df_features.columns:
        print(f"   {feature}:")
        print(f"      Mean: {df_features[feature].mean():.3f}")
        print(f"      Std:  {df_features[feature].std():.3f}")
        print(f"      Min:  {df_features[feature].min():.3f}")
        print(f"      Max:  {df_features[feature].max():.3f}")

print("\n" + "=" * 80)
print("✅ FEATURE ENGINEERING COMPLETE!")
print("=" * 80)
print("\n🎯 Next Step: Run '04_exploratory_analysis.py' to analyze correlations and create visualizations")

