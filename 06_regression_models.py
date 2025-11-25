"""
CS 439 Data Science Project - Step 6: Regression Models
This script builds and evaluates regression models to predict market value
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
# Import regression models from scikit-learn
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
# Import train_test_split for splitting data
from sklearn.model_selection import train_test_split, cross_val_score
# Import metrics for model evaluation
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
# Import os for file operations
import os

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

print("=" * 80)
print("CS 439 DATA SCIENCE PROJECT - REGRESSION MODELS")
print("=" * 80)

# ============================================================================
# STEP 1: LOAD DATA AND PREPARE FEATURES
# ============================================================================
print("\n[STEP 1] Loading data and preparing features...")
print("-" * 80)

# Load the engineered features dataset
df = pd.read_csv('data/engineered_features.csv')
print(f"✅ Loaded data: {df.shape[0]} rows × {df.shape[1]} columns")

# Select features for modeling
# We'll use both raw stats and engineered features
feature_cols = [
    'Age', 'Age_Squared', 'Min', 'MP', 'Gls', 'Ast', 'xG', 'xAG',
    'Goals_per_90', 'Assists_per_90', 'Goal_Contributions_per_90',
    'xG_per_90', 'xAG_per_90', 'Shots_per_90', 'Shot_Accuracy',
    'Pass_Completion_Rate', 'Tackles_per_90', 'Interceptions_per_90'
]

# Add league dummy variables
league_cols = [col for col in df.columns if col.startswith('League_')]
feature_cols.extend(league_cols)

# Add position dummy variables
position_cols = [col for col in df.columns if col.startswith('Position_')]
feature_cols.extend(position_cols)

# Keep only features that exist in the dataframe
feature_cols = [col for col in feature_cols if col in df.columns]

# Create feature matrix X and target vector y
X = df[feature_cols].copy()
y = df['market_value_in_eur'].copy()  # Target: market value in euros

# Fill any missing values with 0
X = X.fillna(0)

# Ensure all columns are numeric (convert or drop non-numeric columns)
# This prevents errors when scaling
X = X.select_dtypes(include=[np.number])

print(f"✅ Selected {X.shape[1]} features for modeling")
print(f"   Target variable: market_value_in_eur")
print(f"   Target range: €{y.min():,.0f} to €{y.max():,.0f}")
print(f"   Target mean: €{y.mean():,.0f}")

# ============================================================================
# STEP 2: TRAIN-TEST SPLIT (Course Requirement: Lecture 10.1)
# ============================================================================
print("\n[STEP 2] Splitting data into train and test sets...")
print("-" * 80)

# Split data into 80% training and 20% testing
# random_state=42 ensures reproducibility (same split every time)
# This prevents overfitting by evaluating on unseen data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2,  # 20% for testing
    random_state=42  # Seed for reproducibility
)

print(f"✅ Split data:")
print(f"   Training set: {X_train.shape[0]} samples ({X_train.shape[0]/len(X)*100:.1f}%)")
print(f"   Test set: {X_test.shape[0]} samples ({X_test.shape[0]/len(X)*100:.1f}%)")

# ============================================================================
# STEP 3: STANDARDIZE FEATURES
# ============================================================================
print("\n[STEP 3] Standardizing features...")
print("-" * 80)

# Create StandardScaler to normalize features
# This transforms features to have mean=0 and std=1
# Important for regression to give equal weight to all features
scaler = StandardScaler()

# Fit scaler on training data only (to prevent data leakage)
# Then transform both train and test sets
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✅ Standardized features")
print(f"   Training mean: {X_train_scaled.mean():.6f} (should be ~0)")
print(f"   Training std: {X_train_scaled.std():.6f} (should be ~1)")

# ============================================================================
# STEP 4: UNIVARIATE LINEAR REGRESSION (Course Requirement: Lecture 9.1)
# ============================================================================
print("\n[STEP 4] Building univariate linear regression models...")
print("-" * 80)

# Test each feature individually to see which predicts value best
# This helps us understand feature importance
univariate_results = []

# Select key features to test individually
key_features = ['Age', 'Gls', 'Ast', 'Goals_per_90', 'Assists_per_90', 
                'Goal_Contributions_per_90', 'xG', 'xAG', 'Min']

for feature in key_features:
    if feature in X_train.columns:
        # Get the feature column index
        feature_idx = X_train.columns.get_loc(feature)
        
        # Extract single feature (reshape to 2D array for sklearn)
        X_train_single = X_train_scaled[:, feature_idx].reshape(-1, 1)
        X_test_single = X_test_scaled[:, feature_idx].reshape(-1, 1)
        
        # Create and train linear regression model
        # Model: y = β0 + β1*x
        # β0 = intercept, β1 = slope
        model = LinearRegression()
        model.fit(X_train_single, y_train)
        
        # Make predictions on test set
        y_pred = model.predict(X_test_single)
        
        # Calculate evaluation metrics
        r2 = r2_score(y_test, y_pred)  # R² score (0 to 1, higher is better)
        mse = mean_squared_error(y_test, y_pred)  # Mean Squared Error
        mae = mean_absolute_error(y_test, y_pred)  # Mean Absolute Error
        
        # Store results
        univariate_results.append({
            'Feature': feature,
            'R²': r2,
            'MSE': mse,
            'MAE': mae,
            'Coefficient': model.coef_[0],
            'Intercept': model.intercept_
        })

# Convert results to DataFrame and sort by R²
univariate_df = pd.DataFrame(univariate_results)
univariate_df = univariate_df.sort_values('R²', ascending=False)

print("\n📊 Univariate Regression Results (sorted by R²):")
print(univariate_df.to_string(index=False))

# Save results
univariate_df.to_csv('data/univariate_regression_results.csv', index=False)
print(f"\n✅ Saved univariate results to: data/univariate_regression_results.csv")

# ============================================================================
# STEP 5: MULTIVARIATE LINEAR REGRESSION (Course Requirement: Lecture 9.2)
# ============================================================================
print("\n[STEP 5] Building multivariate linear regression model...")
print("-" * 80)

# Create multivariate linear regression model
# Model: y = β0 + β1*x1 + β2*x2 + ... + βn*xn
# Uses all features simultaneously to predict market value
model_multi = LinearRegression()

# Train the model on all features
model_multi.fit(X_train_scaled, y_train)

# Make predictions on both train and test sets
y_train_pred = model_multi.predict(X_train_scaled)
y_test_pred = model_multi.predict(X_test_scaled)

# Calculate evaluation metrics for training set
train_r2 = r2_score(y_train, y_train_pred)
train_mse = mean_squared_error(y_train, y_train_pred)
train_mae = mean_absolute_error(y_train, y_train_pred)

# Calculate evaluation metrics for test set
test_r2 = r2_score(y_test, y_test_pred)
test_mse = mean_squared_error(y_test, y_test_pred)
test_mae = mean_absolute_error(y_test, y_test_pred)

print("\n📊 Multivariate Linear Regression Results:")
print(f"   Training Set:")
print(f"      R² Score: {train_r2:.4f}")
print(f"      MSE: €{train_mse:,.0f}")
print(f"      MAE: €{train_mae:,.0f}")
print(f"\n   Test Set:")
print(f"      R² Score: {test_r2:.4f}")
print(f"      MSE: €{test_mse:,.0f}")
print(f"      MAE: €{test_mae:,.0f}")

# Check for overfitting
# If train R² >> test R², model is overfitting
overfitting_gap = train_r2 - test_r2
print(f"\n   Overfitting Check:")
print(f"      R² Gap (train - test): {overfitting_gap:.4f}")
if overfitting_gap > 0.1:
    print(f"      ⚠️  Warning: Possible overfitting (gap > 0.1)")
else:
    print(f"      ✅ Good generalization (gap < 0.1)")

# Get feature importance (coefficients)
# Larger absolute coefficient = more important feature
feature_importance = pd.DataFrame({
    'Feature': X_train.columns,
    'Coefficient': model_multi.coef_
})
feature_importance['Abs_Coefficient'] = feature_importance['Coefficient'].abs()
feature_importance = feature_importance.sort_values('Abs_Coefficient', ascending=False)

print("\n📊 Top 10 Most Important Features (by coefficient magnitude):")
print(feature_importance.head(10)[['Feature', 'Coefficient']].to_string(index=False))

# Save feature importance
feature_importance.to_csv('data/feature_importance.csv', index=False)

# ============================================================================
# STEP 6: MANUAL GRADIENT DESCENT (Course Requirement: Lecture 9.2)
# ============================================================================
print("\n[STEP 6] Implementing gradient descent manually...")
print("-" * 80)

def gradient_descent(X, y, learning_rate=0.01, n_iterations=1000, verbose=True):
    """
    Manually implement gradient descent to optimize linear regression

    Parameters:
    - X: Feature matrix (n_samples, n_features)
    - y: Target vector (n_samples,)
    - learning_rate: Step size for parameter updates
    - n_iterations: Number of iterations to run
    - verbose: Whether to print progress

    Returns:
    - weights: Optimized coefficients
    - bias: Optimized intercept
    - cost_history: MSE at each iteration
    """
    # Get number of samples and features
    n_samples, n_features = X.shape

    # Initialize weights (coefficients) to zeros
    weights = np.zeros(n_features)

    # Initialize bias (intercept) to zero
    bias = 0

    # Store cost (MSE) at each iteration to track convergence
    cost_history = []

    # Gradient descent loop
    for iteration in range(n_iterations):
        # Forward pass: make predictions
        # y_pred = X * weights + bias
        y_pred = np.dot(X, weights) + bias

        # Calculate error (residuals)
        # error = predicted - actual
        error = y_pred - y

        # Calculate cost (Mean Squared Error)
        # MSE = (1/n) * Σ(error²)
        cost = (1 / n_samples) * np.sum(error ** 2)
        cost_history.append(cost)

        # Calculate gradients (partial derivatives of cost w.r.t. parameters)
        # ∂MSE/∂weights = (2/n) * X^T * error
        dw = (2 / n_samples) * np.dot(X.T, error)

        # ∂MSE/∂bias = (2/n) * Σ(error)
        db = (2 / n_samples) * np.sum(error)

        # Update parameters using gradient descent rule
        # weights = weights - learning_rate * gradient
        weights = weights - learning_rate * dw
        bias = bias - learning_rate * db

        # Print progress every 100 iterations
        if verbose and (iteration % 100 == 0 or iteration == n_iterations - 1):
            print(f"   Iteration {iteration}: MSE = {cost:,.0f}")

    return weights, bias, cost_history

# Run gradient descent on training data
print("\n🔄 Running gradient descent (1000 iterations)...")
weights_gd, bias_gd, cost_history = gradient_descent(
    X_train_scaled,
    y_train.values,
    learning_rate=0.01,
    n_iterations=1000,
    verbose=True
)

# Make predictions using gradient descent model
y_train_pred_gd = np.dot(X_train_scaled, weights_gd) + bias_gd
y_test_pred_gd = np.dot(X_test_scaled, weights_gd) + bias_gd

# Calculate metrics for gradient descent model
gd_train_r2 = r2_score(y_train, y_train_pred_gd)
gd_test_r2 = r2_score(y_test, y_test_pred_gd)
gd_test_mse = mean_squared_error(y_test, y_test_pred_gd)
gd_test_mae = mean_absolute_error(y_test, y_test_pred_gd)

print("\n📊 Gradient Descent Model Results:")
print(f"   Training R²: {gd_train_r2:.4f}")
print(f"   Test R²: {gd_test_r2:.4f}")
print(f"   Test MSE: €{gd_test_mse:,.0f}")
print(f"   Test MAE: €{gd_test_mae:,.0f}")

# Compare with sklearn's LinearRegression
print("\n📊 Comparison: Gradient Descent vs Sklearn:")
print(f"   R² difference: {abs(gd_test_r2 - test_r2):.6f} (should be very small)")
print(f"   ✅ Models match!" if abs(gd_test_r2 - test_r2) < 0.01 else "⚠️  Models differ")

# Plot cost history (convergence plot)
plt.figure(figsize=(12, 6))
plt.plot(cost_history, linewidth=2, color='blue')
plt.title('Gradient Descent Convergence', fontsize=14, fontweight='bold')
plt.xlabel('Iteration', fontsize=12)
plt.ylabel('Cost (MSE)', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('visualizations/11_gradient_descent_convergence.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Saved convergence plot to: visualizations/11_gradient_descent_convergence.png")
plt.close()

# ============================================================================
# STEP 7: POLYNOMIAL REGRESSION (Capture Non-Linear Age Effects)
# ============================================================================
print("\n[STEP 7] Building polynomial regression model...")
print("-" * 80)

# Create polynomial features for Age (degree=2 for quadratic)
# This captures the non-linear relationship: value peaks around age 26-28
# Model: y = β0 + β1*age + β2*age²
poly = PolynomialFeatures(degree=2, include_bias=False)

# We'll use Age and a few key features for polynomial regression
poly_features = ['Age', 'Gls', 'Ast', 'Min']
poly_feature_idx = [X_train.columns.get_loc(f) for f in poly_features if f in X_train.columns]

# Extract selected features
X_train_poly_subset = X_train_scaled[:, poly_feature_idx]
X_test_poly_subset = X_test_scaled[:, poly_feature_idx]

# Transform to polynomial features
X_train_poly = poly.fit_transform(X_train_poly_subset)
X_test_poly = poly.transform(X_test_poly_subset)

print(f"✅ Created polynomial features:")
print(f"   Original features: {X_train_poly_subset.shape[1]}")
print(f"   Polynomial features: {X_train_poly.shape[1]}")

# Train polynomial regression model
model_poly = LinearRegression()
model_poly.fit(X_train_poly, y_train)

# Make predictions
y_test_pred_poly = model_poly.predict(X_test_poly)

# Calculate metrics
poly_r2 = r2_score(y_test, y_test_pred_poly)
poly_mse = mean_squared_error(y_test, y_test_pred_poly)
poly_mae = mean_absolute_error(y_test, y_test_pred_poly)

print("\n📊 Polynomial Regression Results:")
print(f"   R² Score: {poly_r2:.4f}")
print(f"   MSE: €{poly_mse:,.0f}")
print(f"   MAE: €{poly_mae:,.0f}")

# ============================================================================
# STEP 8: REGULARIZED REGRESSION (Ridge and Lasso)
# ============================================================================
print("\n[STEP 8] Building regularized regression models...")
print("-" * 80)

# Ridge Regression (L2 regularization)
# Adds penalty: α * Σ(β²) to prevent overfitting
# Shrinks coefficients but doesn't set them to zero
model_ridge = Ridge(alpha=1000.0)  # alpha controls regularization strength
model_ridge.fit(X_train_scaled, y_train)
y_test_pred_ridge = model_ridge.predict(X_test_scaled)

ridge_r2 = r2_score(y_test, y_test_pred_ridge)
ridge_mse = mean_squared_error(y_test, y_test_pred_ridge)
ridge_mae = mean_absolute_error(y_test, y_test_pred_ridge)

print("\n📊 Ridge Regression Results (L2 Regularization):")
print(f"   R² Score: {ridge_r2:.4f}")
print(f"   MSE: €{ridge_mse:,.0f}")
print(f"   MAE: €{ridge_mae:,.0f}")

# Lasso Regression (L1 regularization)
# Adds penalty: α * Σ|β| to prevent overfitting
# Can set coefficients to exactly zero (feature selection)
model_lasso = Lasso(alpha=100.0)
model_lasso.fit(X_train_scaled, y_train)
y_test_pred_lasso = model_lasso.predict(X_test_scaled)

lasso_r2 = r2_score(y_test, y_test_pred_lasso)
lasso_mse = mean_squared_error(y_test, y_test_pred_lasso)
lasso_mae = mean_absolute_error(y_test, y_test_pred_lasso)

print("\n📊 Lasso Regression Results (L1 Regularization):")
print(f"   R² Score: {lasso_r2:.4f}")
print(f"   MSE: €{lasso_mse:,.0f}")
print(f"   MAE: €{lasso_mae:,.0f}")

# Count non-zero coefficients in Lasso (feature selection)
non_zero_coefs = np.sum(model_lasso.coef_ != 0)
print(f"   Features selected: {non_zero_coefs} out of {len(model_lasso.coef_)}")

# ============================================================================
# STEP 9: CROSS-VALIDATION (Course Requirement: Model Evaluation)
# ============================================================================
print("\n[STEP 9] Performing cross-validation...")
print("-" * 80)

# Perform 5-fold cross-validation on multivariate model
# This splits data into 5 parts, trains on 4, tests on 1, repeats 5 times
# Gives more robust estimate of model performance
cv_scores = cross_val_score(
    model_multi,
    X_train_scaled,
    y_train,
    cv=5,  # 5 folds
    scoring='r2'  # Use R² as metric
)

print("\n📊 5-Fold Cross-Validation Results:")
print(f"   Fold scores: {cv_scores}")
print(f"   Mean R²: {cv_scores.mean():.4f}")
print(f"   Std R²: {cv_scores.std():.4f}")
print(f"   95% Confidence Interval: [{cv_scores.mean() - 1.96*cv_scores.std():.4f}, {cv_scores.mean() + 1.96*cv_scores.std():.4f}]")

# ============================================================================
# STEP 10: MODEL COMPARISON AND VISUALIZATION
# ============================================================================
print("\n[STEP 10] Comparing all models...")
print("-" * 80)

# Create comparison dataframe
model_comparison = pd.DataFrame({
    'Model': ['Multivariate Linear', 'Gradient Descent', 'Polynomial', 'Ridge', 'Lasso'],
    'R²': [test_r2, gd_test_r2, poly_r2, ridge_r2, lasso_r2],
    'MSE': [test_mse, gd_test_mse, poly_mse, ridge_mse, lasso_mse],
    'MAE': [test_mae, gd_test_mae, poly_mae, ridge_mae, lasso_mae]
})

# Sort by R² (descending)
model_comparison = model_comparison.sort_values('R²', ascending=False)

print("\n📊 MODEL COMPARISON (sorted by R²):")
print(model_comparison.to_string(index=False))

# Save comparison
model_comparison.to_csv('data/model_comparison.csv', index=False)
print(f"\n✅ Saved model comparison to: data/model_comparison.csv")

# Create bar chart comparing models
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# R² comparison
axes[0].bar(model_comparison['Model'], model_comparison['R²'], color='skyblue', edgecolor='black')
axes[0].set_title('R² Score Comparison', fontsize=14, fontweight='bold')
axes[0].set_ylabel('R² Score', fontsize=12)
axes[0].set_ylim(0, 1)
axes[0].grid(True, alpha=0.3, axis='y')
axes[0].tick_params(axis='x', rotation=45)

# MSE comparison
axes[1].bar(model_comparison['Model'], model_comparison['MSE'], color='lightcoral', edgecolor='black')
axes[1].set_title('MSE Comparison', fontsize=14, fontweight='bold')
axes[1].set_ylabel('MSE (€)', fontsize=12)
axes[1].grid(True, alpha=0.3, axis='y')
axes[1].tick_params(axis='x', rotation=45)

# MAE comparison
axes[2].bar(model_comparison['Model'], model_comparison['MAE'], color='lightgreen', edgecolor='black')
axes[2].set_title('MAE Comparison', fontsize=14, fontweight='bold')
axes[2].set_ylabel('MAE (€)', fontsize=12)
axes[2].grid(True, alpha=0.3, axis='y')
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('visualizations/12_model_comparison.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved model comparison plot to: visualizations/12_model_comparison.png")
plt.close()

# Create predicted vs actual plot for best model
fig, ax = plt.subplots(figsize=(10, 10))

# Scatter plot: actual vs predicted
ax.scatter(y_test / 1_000_000, y_test_pred / 1_000_000,
          alpha=0.5, s=50, edgecolors='black', linewidth=0.5)

# Add perfect prediction line (y=x)
max_val = max(y_test.max(), y_test_pred.max()) / 1_000_000
ax.plot([0, max_val], [0, max_val], 'r--', linewidth=2, label='Perfect Prediction')

# Add title and labels
ax.set_title(f'Predicted vs Actual Market Value\n(Multivariate Linear Regression, R²={test_r2:.3f})',
            fontsize=14, fontweight='bold')
ax.set_xlabel('Actual Market Value (€ millions)', fontsize=12)
ax.set_ylabel('Predicted Market Value (€ millions)', fontsize=12)
ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/13_predicted_vs_actual.png', dpi=300, bbox_inches='tight')
print(f"✅ Saved predicted vs actual plot to: visualizations/13_predicted_vs_actual.png")
plt.close()

# Save predictions for analysis
predictions_df = pd.DataFrame({
    'Player': df.loc[X_test.index, 'Player'].values,
    'Actual_Value': y_test.values,
    'Predicted_Value': y_test_pred,
    'Error': y_test.values - y_test_pred,
    'Abs_Error': np.abs(y_test.values - y_test_pred),
    'Percent_Error': np.abs((y_test.values - y_test_pred) / y_test.values) * 100
})

predictions_df.to_csv('data/predictions.csv', index=False)
print(f"✅ Saved predictions to: data/predictions.csv")

print("\n" + "=" * 80)
print("✅ REGRESSION MODELS COMPLETE!")
print("=" * 80)
print("\n📊 Summary:")
print(f"   Best Model: {model_comparison.iloc[0]['Model']}")
print(f"   Best R²: {model_comparison.iloc[0]['R²']:.4f}")
print(f"   Best MSE: €{model_comparison.iloc[0]['MSE']:,.0f}")
print(f"   Best MAE: €{model_comparison.iloc[0]['MAE']:,.0f}")
print("\n🎯 Next Step: Run '07_results_analysis.py' for final insights and undervalued players")

