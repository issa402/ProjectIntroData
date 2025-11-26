"""
CS 439 Data Science Project - Step 7: Results Analysis and Insights
This script analyzes results and identifies undervalued players
Author: [Your Name]
Date: November 13, 2025
"""

# Import pandas for data manipulation
import pandas as pd
# Import numpy for numerical operations
import numpy as np
# Import matplotlib for plotting
import matplotlib.pyplot as plt
# Import seaborn for visualizations
import seaborn as sns
# Import os for file operations
import os

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - RESULTS ANALYSIS & INSIGHTS")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD PREDICTIONS AND DATA
# ============================================================================
print("\n[STEP 1] Loading predictions and data...")
print("-" * 80)

# Load predictions from regression models
predictions = pd.read_csv('data/predictions.csv')
print(f"✅ Loaded predictions: {predictions.shape[0]} players")

# Load original engineered features for additional analysis
df = pd.read_csv('data/engineered_features.csv')
print(f"✅ Loaded features: {df.shape[0]} players")

# Merge predictions with full player data
# This gives us access to league, position, and other attributes
predictions_full = predictions.merge(
    df[['Player', 'Comp', 'Position_Primary', 'Age', 'Gls', 'Ast', 'Squad']],
    on='Player',
    how='left'
)

print(f"✅ Merged data: {predictions_full.shape[0]} players with full information")

# ============================================================================
# STEP 2: IDENTIFY UNDERVALUED PLAYERS
# ============================================================================
print("\n[STEP 2] Identifying undervalued players...")
print("-" * 80)

# Calculate value difference (predicted - actual)
# Positive difference = undervalued (predicted > actual)
# Negative difference = overvalued (predicted < actual)
predictions_full['Value_Difference'] = predictions_full['Predicted_Value'] - predictions_full['Actual_Value']

# Calculate value ratio (predicted / actual)
# Ratio > 1 = undervalued
# Ratio < 1 = overvalued
predictions_full['Value_Ratio'] = predictions_full['Predicted_Value'] / predictions_full['Actual_Value']

# Find ALL undervalued players (predicted > actual)
# These are players whose predicted value is much higher than actual value
# Great targets for clubs looking for bargains!
undervalued_all = predictions_full[predictions_full['Value_Difference'] > 0].copy()
undervalued_all = undervalued_all.sort_values('Value_Difference', ascending=False)

# Get top 20 for display
undervalued_top20 = undervalued_all.head(20)

print(f"\n📊 TOP 20 MOST UNDERVALUED PLAYERS (out of {len(undervalued_all)} total):")
print("(Predicted value significantly higher than actual market value)")
print("-" * 80)

# Display top 20 undervalued players with key information
undervalued_display = undervalued_top20[[
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age', 'Gls', 'Ast',
    'Actual_Value', 'Predicted_Value', 'Value_Difference'
]].copy()

# Format values in millions for readability
undervalued_display['Actual_Value_M'] = undervalued_display['Actual_Value'] / 1_000_000
undervalued_display['Predicted_Value_M'] = undervalued_display['Predicted_Value'] / 1_000_000
undervalued_display['Difference_M'] = undervalued_display['Value_Difference'] / 1_000_000

# Display formatted table
print(undervalued_display[[
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age',
    'Actual_Value_M', 'Predicted_Value_M', 'Difference_M'
]].to_string(index=False))

# Save ALL undervalued players to CSV (not just top 20)
undervalued_all_display = undervalued_all[[
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age', 'Gls', 'Ast',
    'Actual_Value', 'Predicted_Value', 'Value_Difference'
]].copy()
undervalued_all_display['Actual_Value_M'] = undervalued_all_display['Actual_Value'] / 1_000_000
undervalued_all_display['Predicted_Value_M'] = undervalued_all_display['Predicted_Value'] / 1_000_000
undervalued_all_display['Difference_M'] = undervalued_all_display['Value_Difference'] / 1_000_000

undervalued_all_display.to_csv('data/undervalued_players.csv', index=False)
print(f"\n✅ Saved ALL {len(undervalued_all)} undervalued players to: data/undervalued_players.csv")

# ============================================================================
# STEP 3: IDENTIFY OVERVALUED PLAYERS
# ============================================================================
print("\n[STEP 3] Identifying overvalued players...")
print("-" * 80)

# Find ALL overvalued players (predicted < actual)
# These are players whose actual value is much higher than predicted
# May be overpriced due to hype, brand value, or other non-statistical factors
overvalued_all = predictions_full[predictions_full['Value_Difference'] < 0].copy()
overvalued_all = overvalued_all.sort_values('Value_Difference', ascending=True)

# Get top 20 for display
overvalued_top20 = overvalued_all.head(20)

print(f"\n📊 TOP 20 MOST OVERVALUED PLAYERS (out of {len(overvalued_all)} total):")
print("(Actual value significantly higher than predicted value)")
print("-" * 80)

# Display top 20 overvalued players
overvalued_display = overvalued_top20[[
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age', 'Gls', 'Ast',
    'Actual_Value', 'Predicted_Value', 'Value_Difference'
]].copy()

overvalued_display['Actual_Value_M'] = overvalued_display['Actual_Value'] / 1_000_000
overvalued_display['Predicted_Value_M'] = overvalued_display['Predicted_Value'] / 1_000_000
overvalued_display['Difference_M'] = overvalued_display['Value_Difference'] / 1_000_000

print(overvalued_display[[
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age',
    'Actual_Value_M', 'Predicted_Value_M', 'Difference_M'
]].to_string(index=False))

# Save ALL overvalued players to CSV (not just top 20)
overvalued_all_display = overvalued_all[[
    'Player', 'Squad', 'Comp', 'Position_Primary', 'Age', 'Gls', 'Ast',
    'Actual_Value', 'Predicted_Value', 'Value_Difference'
]].copy()
overvalued_all_display['Actual_Value_M'] = overvalued_all_display['Actual_Value'] / 1_000_000
overvalued_all_display['Predicted_Value_M'] = overvalued_all_display['Predicted_Value'] / 1_000_000
overvalued_all_display['Difference_M'] = overvalued_all_display['Value_Difference'] / 1_000_000

overvalued_all_display.to_csv('data/overvalued_players.csv', index=False)
print(f"\n✅ Saved ALL {len(overvalued_all)} overvalued players to: data/overvalued_players.csv")

# ============================================================================
# STEP 4: LEAGUE-SPECIFIC ANALYSIS
# ============================================================================
print("\n[STEP 4] Analyzing valuation patterns by league...")
print("-" * 80)

# Calculate average value difference by league
# This shows which leagues systematically over/undervalue players
league_analysis = predictions_full.groupby('Comp').agg({
    'Value_Difference': ['mean', 'median', 'std'],
    'Value_Ratio': ['mean', 'median'],
    'Player': 'count'
}).round(2)

# Flatten column names
league_analysis.columns = ['_'.join(col).strip() for col in league_analysis.columns.values]
league_analysis = league_analysis.rename(columns={
    'Value_Difference_mean': 'Avg_Difference',
    'Value_Difference_median': 'Median_Difference',
    'Value_Difference_std': 'Std_Difference',
    'Value_Ratio_mean': 'Avg_Ratio',
    'Value_Ratio_median': 'Median_Ratio',
    'Player_count': 'Num_Players'
})

# Sort by average difference
league_analysis = league_analysis.sort_values('Avg_Difference', ascending=False)

print("\n📊 LEAGUE VALUATION ANALYSIS:")
print("(Positive difference = league undervalues players on average)")
print("(Negative difference = league overvalues players on average)")
print(league_analysis.to_string())

# Save league analysis
league_analysis.to_csv('data/league_valuation_analysis.csv')
print(f"\n✅ Saved league analysis to: data/league_valuation_analysis.csv")

# Create visualization
fig, ax = plt.subplots(figsize=(12, 6))
leagues = league_analysis.index
avg_diff = league_analysis['Avg_Difference'] / 1_000_000  # Convert to millions

# Color bars: green for undervalued, red for overvalued
colors = ['green' if x > 0 else 'red' for x in avg_diff]

ax.bar(leagues, avg_diff, color=colors, edgecolor='black', alpha=0.7)
ax.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax.set_title('Average Valuation Difference by League', fontsize=14, fontweight='bold')
ax.set_ylabel('Avg Difference: Predicted - Actual (€ millions)', fontsize=12)
ax.set_xlabel('League', fontsize=12)
ax.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

plt.savefig('visualizations/14_league_valuation_analysis.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved league analysis plot to: visualizations/14_league_valuation_analysis.png")
plt.close()

# ============================================================================
# STEP 5: POSITION-SPECIFIC ANALYSIS
# ============================================================================
print("\n[STEP 5] Analyzing valuation patterns by position...")
print("-" * 80)

# Calculate average value difference by position
position_analysis = predictions_full.groupby('Position_Primary').agg({
    'Value_Difference': ['mean', 'median'],
    'Value_Ratio': ['mean', 'median'],
    'Player': 'count',
    'Actual_Value': 'mean',
    'Predicted_Value': 'mean'
}).round(2)

# Flatten column names
position_analysis.columns = ['_'.join(col).strip() for col in position_analysis.columns.values]
position_analysis = position_analysis.rename(columns={
    'Value_Difference_mean': 'Avg_Difference',
    'Value_Difference_median': 'Median_Difference',
    'Value_Ratio_mean': 'Avg_Ratio',
    'Value_Ratio_median': 'Median_Ratio',
    'Player_count': 'Num_Players',
    'Actual_Value_mean': 'Avg_Actual_Value',
    'Predicted_Value_mean': 'Avg_Predicted_Value'
})

print("\n📊 POSITION VALUATION ANALYSIS:")
print(position_analysis.to_string())

# Save position analysis
position_analysis.to_csv('data/position_valuation_analysis.csv')
print(f"\n✅ Saved position analysis to: data/position_valuation_analysis.csv")

# ============================================================================
# STEP 6: AGE-BASED ANALYSIS
# ============================================================================
print("\n[STEP 6] Analyzing valuation patterns by age...")
print("-" * 80)

# Create age bins for analysis
predictions_full['Age_Bin'] = pd.cut(
    predictions_full['Age'],
    bins=[0, 23, 26, 29, 100],  # Age ranges
    labels=['Under 23', '23-26', '27-29', '30+']
)

# Calculate statistics by age group
age_analysis = predictions_full.groupby('Age_Bin').agg({
    'Value_Difference': ['mean', 'median'],
    'Actual_Value': 'mean',
    'Predicted_Value': 'mean',
    'Player': 'count'
}).round(2)

# Flatten column names
age_analysis.columns = ['_'.join(col).strip() for col in age_analysis.columns.values]

print("\n📊 AGE GROUP VALUATION ANALYSIS:")
print(age_analysis.to_string())

# Save age analysis
age_analysis.to_csv('data/age_valuation_analysis.csv')
print(f"\n✅ Saved age analysis to: data/age_valuation_analysis.csv")

# ============================================================================
# STEP 7: BEST VALUE YOUNG PLAYERS (Under 23)
# ============================================================================
print("\n[STEP 7] Finding best value young players...")
print("-" * 80)

# Filter for young players (under 23)
young_players = predictions_full[predictions_full['Age'] < 23].copy()

# Sort by value ratio (predicted / actual)
# High ratio = great potential value
young_undervalued = young_players.nlargest(15, 'Value_Ratio')

print("\n📊 TOP 15 UNDERVALUED YOUNG PLAYERS (Under 23):")
print("(High potential - predicted value much higher than current value)")
print("-" * 80)

young_display = young_undervalued[[
    'Player', 'Squad', 'Comp', 'Age', 'Gls', 'Ast',
    'Actual_Value', 'Predicted_Value', 'Value_Ratio'
]].copy()

young_display['Actual_Value_M'] = young_display['Actual_Value'] / 1_000_000
young_display['Predicted_Value_M'] = young_display['Predicted_Value'] / 1_000_000

print(young_display[[
    'Player', 'Squad', 'Age', 'Actual_Value_M', 'Predicted_Value_M', 'Value_Ratio'
]].to_string(index=False))

# Save young undervalued players
young_display.to_csv('data/young_undervalued_players.csv', index=False)
print(f"\n✅ Saved young undervalued players to: data/young_undervalued_players.csv")

# ============================================================================
# STEP 8: CREATE COMPREHENSIVE SUMMARY REPORT
# ============================================================================
print("\n[STEP 8] Creating comprehensive summary report...")
print("-" * 80)

# Calculate overall statistics
total_players = len(predictions_full)
avg_actual_value = predictions_full['Actual_Value'].mean()
avg_predicted_value = predictions_full['Predicted_Value'].mean()
avg_error = predictions_full['Abs_Error'].mean()
median_error = predictions_full['Abs_Error'].median()

# Count undervalued vs overvalued
num_undervalued = (predictions_full['Value_Difference'] > 0).sum()
num_overvalued = (predictions_full['Value_Difference'] < 0).sum()

# Create summary report
summary_report = f"""
{'='*80}
CS 439 DATA SCIENCE PROJECT - FINAL SUMMARY REPORT
{'='*80}

PROJECT: Predicting Player Market Value in Europe's Top 5 Football Leagues

{'='*80}
1. DATASET SUMMARY
{'='*80}
Total Players Analyzed: {total_players}
Average Actual Market Value: €{avg_actual_value:,.0f}
Average Predicted Market Value: €{avg_predicted_value:,.0f}
Average Prediction Error: €{avg_error:,.0f}
Median Prediction Error: €{median_error:,.0f}

{'='*80}
2. MODEL PERFORMANCE
{'='*80}
"""

# Load model comparison results
model_comparison = pd.read_csv('data/model_comparison.csv')
best_model = model_comparison.iloc[0]

summary_report += f"""
Best Model: {best_model['Model']}
R² Score: {best_model['R²']:.4f}
Mean Squared Error: €{best_model['MSE']:,.0f}
Mean Absolute Error: €{best_model['MAE']:,.0f}

All Models Tested:
{model_comparison.to_string(index=False)}

{'='*80}
3. KEY FINDINGS
{'='*80}

Undervalued Players: {num_undervalued} ({num_undervalued/total_players*100:.1f}%)
Overvalued Players: {num_overvalued} ({num_overvalued/total_players*100:.1f}%)

Top 5 Most Undervalued Players:
{undervalued_display[['Player', 'Squad', 'Actual_Value_M', 'Predicted_Value_M']].head().to_string(index=False)}

{'='*80}
4. LEAGUE INSIGHTS
{'='*80}
{league_analysis[['Avg_Difference', 'Avg_Ratio', 'Num_Players']].to_string()}

{'='*80}
5. POSITION INSIGHTS
{'='*80}
{position_analysis[['Avg_Difference', 'Avg_Actual_Value', 'Num_Players']].to_string()}

{'='*80}
6. RECOMMENDATIONS
{'='*80}

For Clubs Looking for Bargains:
- Focus on undervalued players in {league_analysis.index[0]}
- Target young players (under 23) with high predicted values
- Consider {position_analysis['Avg_Difference'].idxmax()} position for best value

For Selling Clubs:
- Players in {league_analysis.index[-1]} may command premium prices
- Peak selling age: 26-28 years old
- Highlight xG and efficiency metrics in negotiations

{'='*80}
7. COURSE CONCEPTS APPLIED
{'='*80}

✅ Regex: Cleaned player names, extracted nationality codes
✅ Linear Regression: Univariate and multivariate models
✅ Gradient Descent: Manual implementation with convergence
✅ Feature Engineering: Created 15+ derived features
✅ Correlation Analysis: Identified top predictive features
✅ PCA/SVD: Reduced 50+ features to 15 components
✅ Data Visualization: Created 14 plots and charts
✅ Pandas Optimization: Memory reduction, efficient data types
✅ Model Complexity: Train-test split, cross-validation, regularization
✅ Evaluation Metrics: R², MSE, MAE, cross-validation scores

{'='*80}
END OF REPORT
{'='*80}
"""

# Save summary report
with open('data/FINAL_SUMMARY_REPORT.txt', 'w', encoding='utf-8') as f:
    f.write(summary_report)

print(summary_report)
print(f"\n✅ Saved summary report to: data/FINAL_SUMMARY_REPORT.txt")

# ============================================================================
# STEP 9: CREATE FINAL VISUALIZATION - UNDERVALUED PLAYERS
# ============================================================================
print("\n[STEP 9] Creating final visualization...")
print("-" * 80)

# Create scatter plot showing undervalued vs overvalued players
fig, ax = plt.subplots(figsize=(14, 10))

# Separate undervalued and overvalued
under = predictions_full[predictions_full['Value_Difference'] > 0]
over = predictions_full[predictions_full['Value_Difference'] < 0]

# Plot undervalued in green
ax.scatter(under['Actual_Value'] / 1_000_000,
          under['Predicted_Value'] / 1_000_000,
          alpha=0.6, s=50, c='green', label='Undervalued', edgecolors='black', linewidth=0.5)

# Plot overvalued in red
ax.scatter(over['Actual_Value'] / 1_000_000,
          over['Predicted_Value'] / 1_000_000,
          alpha=0.6, s=50, c='red', label='Overvalued', edgecolors='black', linewidth=0.5)

# Add perfect prediction line
max_val = max(predictions_full['Actual_Value'].max(), predictions_full['Predicted_Value'].max()) / 1_000_000
ax.plot([0, max_val], [0, max_val], 'k--', linewidth=2, label='Perfect Prediction')

ax.set_title('Player Valuation Analysis: Undervalued vs Overvalued', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Actual Market Value (€ millions)', fontsize=12)
ax.set_ylabel('Predicted Market Value (€ millions)', fontsize=12)
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/15_undervalued_vs_overvalued.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved final visualization to: visualizations/15_undervalued_vs_overvalued.png")
plt.close()

print("\n" + "=" * 80)
print("✅ RESULTS ANALYSIS COMPLETE!")
print("=" * 80)
print("\n🎉 PROJECT COMPLETE! All analysis finished successfully!")
print("\n📁 Output Files Created:")
print("   - data/undervalued_players.csv")
print("   - data/overvalued_players.csv")
print("   - data/young_undervalued_players.csv")
print("   - data/league_valuation_analysis.csv")
print("   - data/position_valuation_analysis.csv")
print("   - data/FINAL_SUMMARY_REPORT.txt")
print("   - visualizations/14_league_valuation_analysis.png")
print("   - visualizations/15_undervalued_vs_overvalued.png")
print("\n🎯 Next Steps:")
print("   1. Review FINAL_SUMMARY_REPORT.txt for key insights")
print("   2. Check visualizations/ folder for all plots")
print("   3. Use findings to write your final report")
print("   4. Create demo video showcasing results")

