"""
CS 439 Data Science Project - Step 4: Exploratory Data Analysis
This script performs correlation analysis and creates visualizations
Author: [Your Name]
Date: November 13, 2025
"""

# Import pandas for data manipulation
import pandas as pd
# Import numpy for numerical operations
import numpy as np
# Import matplotlib for creating plots
import matplotlib.pyplot as plt
# Import seaborn for statistical visualizations
import seaborn as sns
# Import scipy for statistical tests
from scipy import stats
# Import os for file operations
import os

# Set visualization style
sns.set_style("whitegrid")  # Use a clean grid background
plt.rcParams['figure.figsize'] = (12, 8)  # Set default figure size
plt.rcParams['font.size'] = 10  # Set default font size

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - EXPLORATORY DATA ANALYSIS")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD ENGINEERED FEATURES
# ============================================================================
print("\n[STEP 1] Loading engineered features...")
print("-" * 80)

# Load the feature-engineered dataset from previous step
df = pd.read_csv('data/engineered_features.csv')
print(f"✅ Loaded engineered features: {df.shape[0]} rows × {df.shape[1]} columns")

# Create visualizations directory if it doesn't exist
# This will store all our plots and charts
os.makedirs('visualizations', exist_ok=True)
print(f"✅ Created 'visualizations' directory for saving plots")

# ============================================================================
# STEP 2: CORRELATION ANALYSIS (Course Requirement: Lecture 7.1)
# ============================================================================
print("\n[STEP 2] Calculating correlations with market value...")
print("-" * 80)

# Select numeric columns for correlation analysis
# We exclude categorical columns and identifiers
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# Remove the target variable and its transformations from features
# We want to see how other features correlate with market value
features_for_correlation = [col for col in numeric_cols 
                            if col not in ['market_value_in_eur', 'Log_Market_Value', 'Value_per_Goal']]

# Calculate Pearson correlation coefficient between each feature and market value
# Pearson correlation measures linear relationship (-1 to +1)
# -1 = perfect negative correlation, 0 = no correlation, +1 = perfect positive correlation
correlations = {}
for feature in features_for_correlation:
    # Calculate correlation, handling any NaN values
    corr, p_value = stats.pearsonr(df[feature].fillna(0), df['market_value_in_eur'])
    correlations[feature] = {
        'correlation': corr,
        'p_value': p_value,
        'significant': p_value < 0.05  # Statistical significance at 95% confidence
    }

# Convert to DataFrame for easier viewing
corr_df = pd.DataFrame(correlations).T
# Sort by absolute correlation value (strongest correlations first)
corr_df = corr_df.sort_values('correlation', key=abs, ascending=False)

# Display top 20 correlations
print("\n📊 Top 20 Features Correlated with Market Value:")
print(corr_df.head(20).to_string())

# Save correlation results to CSV
corr_df.to_csv('data/correlation_analysis.csv')
print(f"\n✅ Saved correlation analysis to: data/correlation_analysis.csv")

# ============================================================================
# STEP 3: CREATE CORRELATION HEATMAP
# ============================================================================
print("\n[STEP 3] Creating correlation heatmap...")
print("-" * 80)

# Select key features for heatmap (too many features makes it unreadable)
key_features = [
    'market_value_in_eur', 'Age', 'Gls', 'Ast', 'xG', 'xAG',
    'Goals_per_90', 'Assists_per_90', 'Goal_Contributions_per_90',
    'Shot_Accuracy', 'Pass_Completion_Rate', 'Min', 'MP'
]

# Keep only features that exist in the dataframe
key_features = [f for f in key_features if f in df.columns]

# Calculate correlation matrix for key features
# This shows correlation between all pairs of features
corr_matrix = df[key_features].corr()

# Create the heatmap
plt.figure(figsize=(14, 10))  # Create a large figure
# Use seaborn to create a colored heatmap
# annot=True shows correlation values in each cell
# fmt='.2f' formats numbers to 2 decimal places
# cmap='coolwarm' uses blue for negative, red for positive correlations
# center=0 centers the color scale at zero
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})

# Add title and labels
plt.title('Correlation Heatmap: Key Features vs Market Value', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Features', fontsize=12)
plt.ylabel('Features', fontsize=12)

# Rotate x-axis labels for better readability
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)

# Adjust layout to prevent label cutoff
plt.tight_layout()

# Save the plot
plt.savefig('visualizations/01_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved correlation heatmap to: visualizations/01_correlation_heatmap.png")
plt.close()  # Close the figure to free memory

# ============================================================================
# STEP 4: SCATTER PLOT - AGE VS MARKET VALUE
# ============================================================================
print("\n[STEP 4] Creating Age vs Market Value scatter plot...")
print("-" * 80)

# Create figure with subplots
fig, ax = plt.subplots(figsize=(14, 8))

# Create scatter plot colored by league
# Each league gets a different color
leagues = df['Comp'].unique()
colors = sns.color_palette("husl", len(leagues))  # Generate distinct colors

# Plot each league separately to create legend
for league, color in zip(leagues, colors):
    # Filter data for this league
    league_data = df[df['Comp'] == league]
    # Create scatter plot for this league
    ax.scatter(league_data['Age'], 
              league_data['market_value_in_eur'] / 1_000_000,  # Convert to millions
              alpha=0.6,  # Transparency (0=invisible, 1=opaque)
              s=50,  # Point size
              c=[color],  # Color for this league
              label=league,  # Legend label
              edgecolors='black',  # Black outline for points
              linewidth=0.5)

# Add title and labels
ax.set_title('Player Age vs Market Value by League', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Age (years)', fontsize=12)
ax.set_ylabel('Market Value (€ millions)', fontsize=12)

# Add grid for easier reading
ax.grid(True, alpha=0.3)

# Add legend
ax.legend(title='League', loc='upper right', frameon=True, shadow=True)

# Adjust layout
plt.tight_layout()

# Save the plot
plt.savefig('visualizations/02_age_vs_value.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved Age vs Value plot to: visualizations/02_age_vs_value.png")
plt.close()

# ============================================================================
# STEP 5: SCATTER PLOT - GOALS VS MARKET VALUE
# ============================================================================
print("\n[STEP 5] Creating Goals vs Market Value scatter plot...")
print("-" * 80)

# Create figure
fig, ax = plt.subplots(figsize=(14, 8))

# Create scatter plot colored by position
positions = df['Position_Primary'].unique()
colors = sns.color_palette("Set2", len(positions))

# Plot each position separately
for position, color in zip(positions, colors):
    pos_data = df[df['Position_Primary'] == position]
    ax.scatter(pos_data['Gls'],
              pos_data['market_value_in_eur'] / 1_000_000,
              alpha=0.6,
              s=50,
              c=[color],
              label=position,
              edgecolors='black',
              linewidth=0.5)

# Add title and labels
ax.set_title('Goals Scored vs Market Value by Position', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Goals Scored', fontsize=12)
ax.set_ylabel('Market Value (€ millions)', fontsize=12)
ax.grid(True, alpha=0.3)
ax.legend(title='Position', loc='upper left', frameon=True, shadow=True)

plt.tight_layout()
plt.savefig('visualizations/03_goals_vs_value.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved Goals vs Value plot to: visualizations/03_goals_vs_value.png")
plt.close()

# ============================================================================
# STEP 6: BOX PLOT - MARKET VALUE DISTRIBUTION BY LEAGUE
# ============================================================================
print("\n[STEP 6] Creating market value distribution by league...")
print("-" * 80)

# Create figure
fig, ax = plt.subplots(figsize=(14, 8))

# Create box plot
# Box plot shows median, quartiles, and outliers
# Box = 25th to 75th percentile, line = median, whiskers = 1.5*IQR
sns.boxplot(data=df, x='Comp', y='market_value_in_eur', ax=ax, palette='Set3')

# Add title and labels
ax.set_title('Market Value Distribution by League', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('League', fontsize=12)
ax.set_ylabel('Market Value (€)', fontsize=12)

# Format y-axis to show values in millions
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'€{x/1e6:.1f}M'))

# Rotate x-axis labels
plt.xticks(rotation=45, ha='right')

# Add grid
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('visualizations/04_value_by_league.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved value by league plot to: visualizations/04_value_by_league.png")
plt.close()

# ============================================================================
# STEP 7: BAR CHART - TOP 20 MOST VALUABLE PLAYERS
# ============================================================================
print("\n[STEP 7] Creating top 20 most valuable players chart...")
print("-" * 80)

# Get top 20 players by market value
top_20 = df.nlargest(20, 'market_value_in_eur')[['Player', 'market_value_in_eur', 'Comp', 'Position_Primary']]

# Create figure
fig, ax = plt.subplots(figsize=(14, 10))

# Create horizontal bar chart
# Use different colors for different leagues
league_colors = {league: color for league, color in zip(df['Comp'].unique(), sns.color_palette("husl", len(df['Comp'].unique())))}
colors = [league_colors[league] for league in top_20['Comp']]

# Create bars
bars = ax.barh(range(len(top_20)), top_20['market_value_in_eur'] / 1_000_000, color=colors, edgecolor='black', linewidth=0.5)

# Set y-axis labels to player names
ax.set_yticks(range(len(top_20)))
ax.set_yticklabels(top_20['Player'])

# Add title and labels
ax.set_title('Top 20 Most Valuable Players', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Market Value (€ millions)', fontsize=12)
ax.set_ylabel('Player', fontsize=12)

# Add value labels on bars
for i, (bar, value) in enumerate(zip(bars, top_20['market_value_in_eur'])):
    ax.text(value / 1_000_000 + 1, i, f'€{value/1e6:.1f}M',
            va='center', fontsize=9)

# Add grid
ax.grid(True, alpha=0.3, axis='x')

# Invert y-axis so highest value is at top
ax.invert_yaxis()

plt.tight_layout()
plt.savefig('visualizations/05_top_20_players.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved top 20 players chart to: visualizations/05_top_20_players.png")
plt.close()

# ============================================================================
# STEP 8: HISTOGRAM - MARKET VALUE DISTRIBUTION
# ============================================================================
print("\n[STEP 8] Creating market value distribution histogram...")
print("-" * 80)

# Create figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Left plot: Original market value distribution
ax1.hist(df['market_value_in_eur'] / 1_000_000, bins=50, color='skyblue', edgecolor='black', alpha=0.7)
ax1.set_title('Market Value Distribution (Original)', fontsize=14, fontweight='bold')
ax1.set_xlabel('Market Value (€ millions)', fontsize=12)
ax1.set_ylabel('Frequency (Number of Players)', fontsize=12)
ax1.grid(True, alpha=0.3, axis='y')

# Add mean and median lines
mean_val = df['market_value_in_eur'].mean() / 1_000_000
median_val = df['market_value_in_eur'].median() / 1_000_000
ax1.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean: €{mean_val:.1f}M')
ax1.axvline(median_val, color='green', linestyle='--', linewidth=2, label=f'Median: €{median_val:.1f}M')
ax1.legend()

# Right plot: Log-transformed market value distribution
ax2.hist(df['Log_Market_Value'], bins=50, color='lightcoral', edgecolor='black', alpha=0.7)
ax2.set_title('Market Value Distribution (Log-Transformed)', fontsize=14, fontweight='bold')
ax2.set_xlabel('Log(Market Value)', fontsize=12)
ax2.set_ylabel('Frequency (Number of Players)', fontsize=12)
ax2.grid(True, alpha=0.3, axis='y')

# Add mean and median lines
mean_log = df['Log_Market_Value'].mean()
median_log = df['Log_Market_Value'].median()
ax2.axvline(mean_log, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_log:.2f}')
ax2.axvline(median_log, color='green', linestyle='--', linewidth=2, label=f'Median: {median_log:.2f}')
ax2.legend()

plt.tight_layout()
plt.savefig('visualizations/06_value_distribution.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved value distribution plot to: visualizations/06_value_distribution.png")
plt.close()

# ============================================================================
# STEP 9: SUMMARY STATISTICS BY LEAGUE
# ============================================================================
print("\n[STEP 9] Calculating summary statistics by league...")
print("-" * 80)

# Group by league and calculate statistics
league_stats = df.groupby('Comp').agg({
    'market_value_in_eur': ['count', 'mean', 'median', 'std', 'min', 'max'],
    'Gls': 'mean',
    'Ast': 'mean',
    'Age': 'mean'
}).round(2)

# Flatten column names
league_stats.columns = ['_'.join(col).strip() for col in league_stats.columns.values]

# Rename for clarity
league_stats = league_stats.rename(columns={
    'market_value_in_eur_count': 'Num_Players',
    'market_value_in_eur_mean': 'Avg_Value',
    'market_value_in_eur_median': 'Median_Value',
    'market_value_in_eur_std': 'Std_Value',
    'market_value_in_eur_min': 'Min_Value',
    'market_value_in_eur_max': 'Max_Value',
    'Gls_mean': 'Avg_Goals',
    'Ast_mean': 'Avg_Assists',
    'Age_mean': 'Avg_Age'
})

print("\n📊 Summary Statistics by League:")
print(league_stats.to_string())

# Save to CSV
league_stats.to_csv('data/league_statistics.csv')
print(f"\n✅ Saved league statistics to: data/league_statistics.csv")

# ============================================================================
# STEP 10: SUMMARY STATISTICS BY POSITION
# ============================================================================
print("\n[STEP 10] Calculating summary statistics by position...")
print("-" * 80)

# Group by position and calculate statistics
position_stats = df.groupby('Position_Primary').agg({
    'market_value_in_eur': ['count', 'mean', 'median'],
    'Gls': 'mean',
    'Ast': 'mean',
    'Goals_per_90': 'mean',
    'Assists_per_90': 'mean'
}).round(2)

# Flatten column names
position_stats.columns = ['_'.join(col).strip() for col in position_stats.columns.values]

print("\n📊 Summary Statistics by Position:")
print(position_stats.to_string())

# Save to CSV
position_stats.to_csv('data/position_statistics.csv')
print(f"\n✅ Saved position statistics to: data/position_statistics.csv")

print("\n" + "=" * 80)
print("✅ EXPLORATORY DATA ANALYSIS COMPLETE!")
print("=" * 80)
print("\n📊 Created 6 visualizations:")
print("   1. Correlation heatmap")
print("   2. Age vs Market Value scatter plot")
print("   3. Goals vs Market Value scatter plot")
print("   4. Market Value by League box plot")
print("   5. Top 20 Most Valuable Players bar chart")
print("   6. Market Value distribution histograms")
print("\n🎯 Next Step: Run '05_pca_analysis.py' for dimensionality reduction")

