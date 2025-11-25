"""
CS 439 Data Science Project - Step 5: PCA and Dimensionality Reduction
This script applies PCA/SVD to reduce feature dimensions
Author: [Your Name]
Date: November 13, 2025
"""

# Import pandas for data manipulation
import pandas as pd
# Import numpy for numerical operations
import numpy as np
# Import matplotlib for plotting
import matplotlib.pyplot as plt
# Import seaborn for statistical visualizations
import seaborn as sns
# Import PCA from scikit-learn for dimensionality reduction
from sklearn.decomposition import PCA
# Import StandardScaler to normalize features
from sklearn.preprocessing import StandardScaler
# Import os for file operations
import os

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - PCA & DIMENSIONALITY REDUCTION")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD DATA AND SELECT NUMERIC FEATURES
# ============================================================================
print("\n[STEP 1] Loading data and selecting numeric features...")
print("-" * 80)

# Load the engineered features dataset
df = pd.read_csv('data/engineered_features.csv')
print(f"✅ Loaded data: {df.shape[0]} rows × {df.shape[1]} columns")

# Select only numeric columns for PCA
# PCA requires numeric data (can't use categorical like player names)
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# Remove target variables and identifiers
# We don't want to include what we're trying to predict
features_for_pca = [col for col in numeric_cols 
                    if col not in ['market_value_in_eur', 'Log_Market_Value', 'Value_per_Goal']]

# Create feature matrix X
# This contains all the features we'll reduce
X = df[features_for_pca].copy()

# Fill any remaining NaN values with 0
# PCA cannot handle missing values
X = X.fillna(0)

print(f"✅ Selected {X.shape[1]} numeric features for PCA")
print(f"   Features: {features_for_pca[:10]}... (showing first 10)")

# ============================================================================
# STEP 2: STANDARDIZE FEATURES (Course Requirement: Feature Scaling)
# ============================================================================
print("\n[STEP 2] Standardizing features...")
print("-" * 80)

# Create a StandardScaler object
# StandardScaler transforms features to have mean=0 and std=1
# This is CRITICAL for PCA because features with larger scales dominate
# Example: Market value (millions) vs Shot Accuracy (0-1) need same scale
scaler = StandardScaler()

# Fit the scaler to the data and transform
# fit() calculates mean and std for each feature
# transform() applies the standardization: (x - mean) / std
X_scaled = scaler.fit_transform(X)

print(f"✅ Standardized {X_scaled.shape[1]} features")
print(f"   Mean of scaled features: {X_scaled.mean():.6f} (should be ~0)")
print(f"   Std of scaled features: {X_scaled.std():.6f} (should be ~1)")

# ============================================================================
# STEP 3: APPLY PCA (Course Requirement: Lecture 6.2 - SVD/PCA)
# ============================================================================
print("\n[STEP 3] Applying PCA...")
print("-" * 80)

# Create PCA object with all components
# n_components=None means keep all components initially
# We'll decide how many to keep based on explained variance
pca = PCA(n_components=None)

# Fit PCA to the scaled data
# This performs Singular Value Decomposition (SVD) internally
# SVD decomposes X = U * Σ * V^T
# Principal components are the columns of V
X_pca = pca.fit_transform(X_scaled)

print(f"✅ Applied PCA: reduced to {X_pca.shape[1]} principal components")

# Get explained variance ratio for each component
# This tells us what % of total variance each component captures
explained_variance = pca.explained_variance_ratio_

# Calculate cumulative explained variance
# This shows total variance captured by first N components
cumulative_variance = np.cumsum(explained_variance)

print(f"\n📊 Variance Explained by Components:")
for i in range(min(10, len(explained_variance))):
    print(f"   PC{i+1}: {explained_variance[i]*100:.2f}% (Cumulative: {cumulative_variance[i]*100:.2f}%)")

# Find number of components needed to explain 90% of variance
n_components_90 = np.argmax(cumulative_variance >= 0.90) + 1
print(f"\n✅ Components needed for 90% variance: {n_components_90}")

# Find number of components needed to explain 95% of variance
n_components_95 = np.argmax(cumulative_variance >= 0.95) + 1
print(f"✅ Components needed for 95% variance: {n_components_95}")

# ============================================================================
# STEP 4: VISUALIZE EXPLAINED VARIANCE (Scree Plot)
# ============================================================================
print("\n[STEP 4] Creating scree plot...")
print("-" * 80)

# Create figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Left plot: Individual explained variance per component
# This shows how much each component contributes
ax1.bar(range(1, len(explained_variance) + 1), explained_variance * 100, 
        color='skyblue', edgecolor='black', alpha=0.7)
ax1.set_title('Explained Variance by Principal Component', fontsize=14, fontweight='bold')
ax1.set_xlabel('Principal Component', fontsize=12)
ax1.set_ylabel('Explained Variance (%)', fontsize=12)
ax1.grid(True, alpha=0.3, axis='y')

# Only show first 20 components for readability
ax1.set_xlim(0, min(21, len(explained_variance) + 1))

# Right plot: Cumulative explained variance
# This shows total variance captured by first N components
ax2.plot(range(1, len(cumulative_variance) + 1), cumulative_variance * 100, 
         marker='o', linestyle='-', color='coral', linewidth=2, markersize=4)
ax2.set_title('Cumulative Explained Variance', fontsize=14, fontweight='bold')
ax2.set_xlabel('Number of Principal Components', fontsize=12)
ax2.set_ylabel('Cumulative Explained Variance (%)', fontsize=12)
ax2.grid(True, alpha=0.3)

# Add horizontal lines at 90% and 95%
ax2.axhline(y=90, color='green', linestyle='--', linewidth=2, label='90% variance')
ax2.axhline(y=95, color='red', linestyle='--', linewidth=2, label='95% variance')

# Add vertical lines showing components needed
ax2.axvline(x=n_components_90, color='green', linestyle=':', linewidth=2, alpha=0.5)
ax2.axvline(x=n_components_95, color='red', linestyle=':', linewidth=2, alpha=0.5)

ax2.legend()
ax2.set_xlim(0, min(31, len(cumulative_variance) + 1))

plt.tight_layout()
plt.savefig('visualizations/07_pca_scree_plot.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved scree plot to: visualizations/07_pca_scree_plot.png")
plt.close()

# ============================================================================
# STEP 5: VISUALIZE PLAYERS IN 2D PRINCIPAL COMPONENT SPACE
# ============================================================================
print("\n[STEP 5] Creating 2D PCA visualization...")
print("-" * 80)

# Create a dataframe with first 2 principal components
# These capture the most variance in the data
pca_df = pd.DataFrame({
    'PC1': X_pca[:, 0],  # First principal component
    'PC2': X_pca[:, 1],  # Second principal component
    'Player': df['Player'],
    'League': df['Comp'],
    'Position': df['Position_Primary'],
    'Market_Value': df['market_value_in_eur']
})

# Create scatter plot colored by league
fig, ax = plt.subplots(figsize=(14, 10))

# Plot each league with different color
leagues = pca_df['League'].unique()
colors = sns.color_palette("husl", len(leagues))

for league, color in zip(leagues, colors):
    league_data = pca_df[pca_df['League'] == league]
    ax.scatter(league_data['PC1'], league_data['PC2'],
              alpha=0.6, s=50, c=[color], label=league,
              edgecolors='black', linewidth=0.5)

# Add title and labels
ax.set_title('Players in 2D Principal Component Space (by League)',
            fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel(f'PC1 ({explained_variance[0]*100:.1f}% variance)', fontsize=12)
ax.set_ylabel(f'PC2 ({explained_variance[1]*100:.1f}% variance)', fontsize=12)
ax.grid(True, alpha=0.3)
ax.legend(title='League', loc='best', frameon=True, shadow=True)

plt.tight_layout()
plt.savefig('visualizations/08_pca_2d_by_league.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved 2D PCA plot (by league) to: visualizations/08_pca_2d_by_league.png")
plt.close()

# Create scatter plot colored by position
fig, ax = plt.subplots(figsize=(14, 10))

positions = pca_df['Position'].unique()
colors = sns.color_palette("Set2", len(positions))

for position, color in zip(positions, colors):
    pos_data = pca_df[pca_df['Position'] == position]
    ax.scatter(pos_data['PC1'], pos_data['PC2'],
              alpha=0.6, s=50, c=[color], label=position,
              edgecolors='black', linewidth=0.5)

ax.set_title('Players in 2D Principal Component Space (by Position)',
            fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel(f'PC1 ({explained_variance[0]*100:.1f}% variance)', fontsize=12)
ax.set_ylabel(f'PC2 ({explained_variance[1]*100:.1f}% variance)', fontsize=12)
ax.grid(True, alpha=0.3)
ax.legend(title='Position', loc='best', frameon=True, shadow=True)

plt.tight_layout()
plt.savefig('visualizations/09_pca_2d_by_position.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved 2D PCA plot (by position) to: visualizations/09_pca_2d_by_position.png")
plt.close()

# ============================================================================
# STEP 6: ANALYZE COMPONENT LOADINGS
# ============================================================================
print("\n[STEP 6] Analyzing principal component loadings...")
print("-" * 80)

# Get the loadings (weights) for each feature in each component
# Loadings show how much each original feature contributes to each PC
loadings = pca.components_.T * np.sqrt(pca.explained_variance_)

# Create dataframe of loadings for first 5 components
loadings_df = pd.DataFrame(
    loadings[:, :5],  # First 5 components
    columns=[f'PC{i+1}' for i in range(5)],
    index=features_for_pca
)

# For each component, show top 10 features with highest absolute loading
print("\n📊 Top 10 Features for Each Principal Component:")
for i in range(min(5, loadings_df.shape[1])):
    pc_name = f'PC{i+1}'
    print(f"\n{pc_name} (explains {explained_variance[i]*100:.2f}% variance):")
    # Sort by absolute value to get strongest contributors
    top_features = loadings_df[pc_name].abs().sort_values(ascending=False).head(10)
    for feature, loading in top_features.items():
        actual_loading = loadings_df.loc[feature, pc_name]
        print(f"   {feature}: {actual_loading:.3f}")

# Save loadings to CSV
loadings_df.to_csv('data/pca_loadings.csv')
print(f"\n✅ Saved PCA loadings to: data/pca_loadings.csv")

# ============================================================================
# STEP 7: CREATE REDUCED DATASET WITH TOP COMPONENTS
# ============================================================================
print("\n[STEP 7] Creating reduced dataset with top principal components...")
print("-" * 80)

# Use 15 components (good balance between dimensionality reduction and variance retention)
n_components_final = 15

# Apply PCA with selected number of components
pca_final = PCA(n_components=n_components_final)
X_pca_final = pca_final.fit_transform(X_scaled)

# Create dataframe with PCA features
pca_features_df = pd.DataFrame(
    X_pca_final,
    columns=[f'PC{i+1}' for i in range(n_components_final)]
)

# Add target variable and identifiers
pca_features_df['market_value_in_eur'] = df['market_value_in_eur'].values
pca_features_df['Log_Market_Value'] = df['Log_Market_Value'].values
pca_features_df['Player'] = df['Player'].values
pca_features_df['League'] = df['Comp'].values
pca_features_df['Position'] = df['Position_Primary'].values

# Save reduced dataset
pca_features_df.to_csv('data/pca_features.csv', index=False)
print(f"✅ Saved PCA-reduced dataset to: data/pca_features.csv")
print(f"   Original features: {X.shape[1]}")
print(f"   Reduced to: {n_components_final} principal components")
print(f"   Variance retained: {pca_final.explained_variance_ratio_.sum()*100:.2f}%")
print(f"   Dimensionality reduction: {(1 - n_components_final/X.shape[1])*100:.1f}%")

# ============================================================================
# STEP 8: VISUALIZE COMPONENT LOADINGS HEATMAP
# ============================================================================
print("\n[STEP 8] Creating component loadings heatmap...")
print("-" * 80)

# Select top 20 features by total contribution across first 5 PCs
top_features_idx = loadings_df.abs().sum(axis=1).sort_values(ascending=False).head(20).index
loadings_top = loadings_df.loc[top_features_idx, ['PC1', 'PC2', 'PC3', 'PC4', 'PC5']]

# Create heatmap
plt.figure(figsize=(10, 12))
sns.heatmap(loadings_top, annot=True, fmt='.2f', cmap='RdBu_r',
            center=0, linewidths=0.5, cbar_kws={"shrink": 0.8})

plt.title('Principal Component Loadings (Top 20 Features)',
         fontsize=14, fontweight='bold', pad=20)
plt.xlabel('Principal Component', fontsize=12)
plt.ylabel('Feature', fontsize=12)
plt.tight_layout()

plt.savefig('visualizations/10_pca_loadings_heatmap.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved loadings heatmap to: visualizations/10_pca_loadings_heatmap.png")
plt.close()

# ============================================================================
# STEP 9: SAVE PCA MODEL AND SCALER
# ============================================================================
print("\n[STEP 9] Saving PCA model and scaler...")
print("-" * 80)

# Save the scaler and PCA model for later use
import pickle

# Save scaler
with open('data/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
print(f"✅ Saved scaler to: data/scaler.pkl")

# Save PCA model
with open('data/pca_model.pkl', 'wb') as f:
    pickle.dump(pca_final, f)
print(f"✅ Saved PCA model to: data/pca_model.pkl")

# ============================================================================
# STEP 10: SUMMARY STATISTICS
# ============================================================================
print("\n[STEP 10] PCA Summary Statistics...")
print("-" * 80)

print("\n📊 PCA SUMMARY:")
print(f"   Original dimensions: {X.shape[1]} features")
print(f"   Reduced dimensions: {n_components_final} principal components")
print(f"   Dimensionality reduction: {(1 - n_components_final/X.shape[1])*100:.1f}%")
print(f"   Total variance retained: {pca_final.explained_variance_ratio_.sum()*100:.2f}%")
print(f"   Components for 90% variance: {n_components_90}")
print(f"   Components for 95% variance: {n_components_95}")

print("\n" + "=" * 80)
print("✅ PCA & DIMENSIONALITY REDUCTION COMPLETE!")
print("=" * 80)
print("\n📊 Created 4 visualizations:")
print("   1. Scree plot (explained variance)")
print("   2. 2D PCA plot colored by league")
print("   3. 2D PCA plot colored by position")
print("   4. Component loadings heatmap")
print("\n🎯 Next Step: Run '06_regression_models.py' to build prediction models")

