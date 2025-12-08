# DEMO SCRIPT - Football Player Market Value Prediction

## HOW TO RUN THE DEMO

**Run one-by-one (RECOMMENDED for demo)**
```
python 01_data_exploration.py
python 02_data_cleaning.py
python 03_feature_engineering.py
python 04_exploratory_analysis.py
python 05_pca_analysis.py
python 06_regression_models.py
python 07_results_analysis.py
```

---

# SCRIPT 1: 01_data_exploration.py

## LINE-BY-LINE BREAKDOWN

### Lines 1-7: Setup
```python
import pandas as pd
import numpy as np
import os
pd.set_option('display.max_columns', 50)
pd.set_option('display.max_rows', 100)
pd.set_option('display.width', 1000)
```
**WHAT IT DOES:** Imports pandas/numpy libraries and sets display options so when I print DataFrames, it shows more columns and rows instead of truncating.
**SHOWS WHEN RUN:** Nothing yet.

### Lines 13-20: Load Dataset Paths
```python
with open('dataset_paths.txt', 'r') as f:
    lines = f.readlines()
    dataset1_path = lines[0].split('=')[1].strip()
    dataset2_path = lines[1].split('=')[1].strip()
```
**WHAT IT DOES:** Reads the `dataset_paths.txt` file that has the Windows paths to my cached Kaggle datasets. Uses string splitting to extract just the path part after the "=" sign.
**SHOWS WHEN RUN:** Nothing visible, just loads paths into variables.

### Lines 22-29: Load Dataset 1
```python
players_full_path = os.path.join(dataset1_path, "players_data-2024_2025.csv")
df_players_full = pd.read_csv(players_full_path)
players_light_path = os.path.join(dataset1_path, "players_data_light-2024_2025.csv")
df_players_light = pd.read_csv(players_light_path)
print(f"Loaded full dataset: {df_players_full.shape[0]} rows x {df_players_full.shape[1]} columns")
print(f"Loaded light dataset: {df_players_light.shape[0]} rows x {df_players_light.shape[1]} columns")
```
**WHAT IT DOES:** Uses `os.path.join()` to build the full file path, then `pd.read_csv()` to load the CSV into a DataFrame. Loads both the full and light versions of player stats.
**SHOWS WHEN RUN:** "Loaded full dataset: 2916 rows x 193 columns" and "Loaded light dataset: 2916 rows x 26 columns"

### Lines 31-43: Explore Dataset 1
```python
print(df_players_light.head())
print(df_players_light.columns.tolist())
missing_counts = df_players_light.isnull().sum()
missing_cols = missing_counts[missing_counts > 0]
```
**WHAT IT DOES:** `.head()` shows first 5 rows. `.columns.tolist()` shows all column names. `.isnull().sum()` counts missing values per column.
**SHOWS WHEN RUN:** First 5 players with their stats, list of all 26 columns, and which columns have missing data.

### Lines 45-51: Check Leagues and Positions
```python
print(df_players_light['Comp'].value_counts())
print(df_players_light['Pos'].value_counts())
```
**WHAT IT DOES:** `.value_counts()` counts how many players in each league and each position.
**SHOWS WHEN RUN:** "eng Premier League: 534, es La Liga: 498..." etc showing player counts per league/position.

### Lines 53-69: Load Dataset 2 (Transfermarkt)
```python
df_players_tm = pd.read_csv(players_tm_path)
df_valuations = pd.read_csv(valuations_path)
df_competitions = pd.read_csv(competitions_path)
df_clubs = pd.read_csv(clubs_path)
```
**WHAT IT DOES:** Loads 4 tables from the Transfermarkt dataset - players, valuations, competitions, clubs.
**SHOWS WHEN RUN:** "Loaded players table: 28728 rows x 12 columns", "Loaded valuations table: 416944 rows x 5 columns" etc.

### Lines 83-91: Summary Statistics
```python
print(df_players_light[['Gls', 'Ast', 'Min']].describe())
print(df_valuations['market_value_in_eur'].describe())
```
**WHAT IT DOES:** `.describe()` calculates count, mean, std, min, 25%, 50%, 75%, max for numeric columns.
**SHOWS WHEN RUN:** Stats like "mean goals: 2.3, max goals: 36" and "mean market value: €5.2M, max: €180M".

**PRODUCES:** Nothing saved - just exploration output

---

# SCRIPT 2: 02_data_cleaning.py

## LINE-BY-LINE BREAKDOWN

### Lines 39-48: Regex Name Cleaning Function
```python
def clean_player_name(name):
    if pd.isna(name):
        return name
    name = str(name)
    name = re.sub(r'\s+', ' ', name)  # Replace multiple spaces with single space
    name = name.strip()                # Remove leading/trailing whitespace
    name = name.title()                # Capitalize each word
    return name
```
**WHAT IT DOES:** Defines a function using regex (`re.sub`) to clean player names. The pattern `\s+` matches one or more whitespace characters and replaces with single space.
**SHOWS WHEN RUN:** Nothing yet, just defines the function.

### Lines 50-57: Apply Name Cleaning
```python
df_stats['Player_Clean'] = df_stats['Player'].apply(clean_player_name)
df_players_tm['full_name'] = (df_players_tm['first_name'].fillna('') + ' ' + df_players_tm['last_name'].fillna('')).str.strip()
df_players_tm['full_name_clean'] = df_players_tm['full_name'].apply(clean_player_name)
```
**WHAT IT DOES:** `.apply()` runs the cleaning function on every row. Creates a new cleaned column for both datasets so they can be matched.
**SHOWS WHEN RUN:** "Cleaned 2916 player names in stats dataset", "Cleaned 28728 player names in Transfermarkt dataset"

### Lines 59-72: Regex Nationality Extraction
```python
def extract_nationality(nation_str):
    if pd.isna(nation_str):
        return None
    nation_str = str(nation_str)
    match = re.search(r'[A-Z]{3}', nation_str)  # Find 3 uppercase letters
    if match:
        return match.group(0)
    else:
        return None
df_stats['Nationality'] = df_stats['Nation'].apply(extract_nationality)
```
**WHAT IT DOES:** Uses regex pattern `[A-Z]{3}` to find exactly 3 uppercase letters (like "ENG", "ESP", "FRA"). `re.search()` finds the first match, `.group(0)` returns the matched text.
**SHOWS WHEN RUN:** "Extracted nationality codes for 2914 players" and a sample table showing "Nation: eng ENG → Nationality: ENG"

### Lines 77-90: Position Standardization
```python
def extract_primary_position(pos_str):
    if pd.isna(pos_str):
        return None
    pos_str = str(pos_str)
    primary_pos = pos_str.split(',')[0].strip()  # Take first position before comma
    return primary_pos
df_stats['Position_Primary'] = df_stats['Pos'].apply(extract_primary_position)
```
**WHAT IT DOES:** Some players have multiple positions like "MF,FW". This splits on comma and takes the first one.
**SHOWS WHEN RUN:** Position distribution: "MF: 892, FW: 621, DF: 987, GK: 416"

### Lines 92-106: Filter Top 5 Leagues
```python
top_5_leagues = ['eng Premier League', 'es La Liga', 'it Serie A', 'de Bundesliga', 'fr Ligue 1']
df_stats_top5 = df_stats[df_stats['Comp'].isin(top_5_leagues)].copy()
```
**WHAT IT DOES:** `.isin()` returns True for rows where Comp column matches any value in the list. Boolean indexing filters to only those rows.
**SHOWS WHEN RUN:** "Filtered to top 5 leagues: 2386 players (from 2916)"

### Lines 108-126: Process Market Valuations
```python
df_valuations['date'] = pd.to_datetime(df_valuations['date'])
df_valuations_sorted = df_valuations.sort_values(['player_id', 'date'], ascending=[True, False])
df_latest_values = df_valuations_sorted.drop_duplicates(subset='player_id', keep='first')
```
**WHAT IT DOES:** Players have multiple valuations over time. Sorts by player and date (newest first), then `drop_duplicates(keep='first')` keeps only the most recent valuation per player.
**SHOWS WHEN RUN:** "Got latest market values for 28728 players"

### Lines 128-147: Merge Datasets
```python
df_merged = df_stats_top5.merge(
    df_players_with_values[merge_cols],
    left_on='Player_Clean',
    right_on='full_name_clean',
    how='inner'
)
df_merged = df_merged.drop_duplicates(subset=['Player', 'Squad', 'Comp'], keep='first')
```
**WHAT IT DOES:** `merge()` joins the two DataFrames on player name. `inner` means only keep rows that match in both. Then removes any duplicate rows.
**SHOWS WHEN RUN:** "Merged datasets: 1547 players matched" and "Match rate: 64.8% of top 5 league players"

### Lines 149-169: Handle Missing Values
```python
df_merged = df_merged[df_merged['market_value_in_eur'].notna()].copy()
df_merged = df_merged[(df_merged['Min'].notna()) & (df_merged['Min'] > 0)].copy()
for col in numeric_cols:
    df_merged[col] = df_merged[col].fillna(0)
```
**WHAT IT DOES:** Removes rows with no market value, removes players with 0 minutes (never played), fills remaining missing numbers with 0.
**SHOWS WHEN RUN:** Missing value counts before cleaning, then "Removed rows with missing market values: 1423 rows remaining"

### Lines 171-188: Memory Optimization
```python
for col in int_cols:
    df_merged[col] = df_merged[col].astype('int32')
for col in categorical_cols:
    df_merged[col] = df_merged[col].astype('category')
```
**WHAT IT DOES:** Converts integers from 64-bit to 32-bit (half memory). Converts string columns to categorical type (much less memory for repeated values like league names).
**SHOWS WHEN RUN:** "Memory usage BEFORE: 1.2 MB", "Memory usage AFTER: 0.5 MB", "Memory saved: 0.7 MB (58%)"

### Lines 190-205: Save Output
```python
os.makedirs('data', exist_ok=True)
df_merged.to_csv('data/cleaned_data.csv', index=False)
```
**WHAT IT DOES:** Creates `data/` folder if it doesn't exist, saves DataFrame to CSV.
**SHOWS WHEN RUN:** "Saved cleaned dataset to: data/cleaned_data.csv" with final summary stats.

**PRODUCES:** `data/cleaned_data.csv`

---

# SCRIPT 3: 03_feature_engineering.py

## LINE-BY-LINE BREAKDOWN

### Lines 18-31: Per-90 Efficiency Metrics
```python
df['90s'] = df['Min'] / 90.0
df['Goals_per_90'] = df['Gls'] / (df['90s'] + 0.01)
df['Assists_per_90'] = df['Ast'] / (df['90s'] + 0.01)
df['Goal_Contributions_per_90'] = df['Goals_per_90'] + df['Assists_per_90']
```
**WHAT IT DOES:** Divides total minutes by 90 to get "full matches played". Then divides goals/assists by this to get per-90 rates. The `+ 0.01` prevents division by zero.
**SHOWS WHEN RUN:** "Created 'Goals_per_90' feature", "Created 'Assists_per_90' feature", etc.

### Lines 32-60: More Efficiency Metrics
```python
df['xG_per_90'] = df['xG'] / (df['90s'] + 0.01)
df['Shot_Accuracy'] = df['SoT'] / (df['Sh'] + 0.01)
df['Pass_Completion_Rate'] = df['Cmp'] / (df['Att'] + 0.01)
df['Tackles_per_90'] = df['Tkl'] / (df['90s'] + 0.01)
```
**WHAT IT DOES:** Creates expected goals per 90, shot accuracy (shots on target / total shots), pass completion rate, tackles per 90.
**SHOWS WHEN RUN:** "Created 'Shot_Accuracy' feature", "Created 'Pass_Completion_Rate' feature"

### Lines 62-81: Age-Based Features
```python
def categorize_age(age):
    if age < 23: return 'Young'
    elif age <= 29: return 'Prime'
    else: return 'Veteran'
df['Age_Group'] = df['Age'].apply(categorize_age)
df['Age_Squared'] = df['Age'] ** 2
```
**WHAT IT DOES:** Creates categorical age groups and Age² for polynomial regression (captures the curved relationship where value peaks around 25-27 then declines).
**SHOWS WHEN RUN:** "Age group distribution: Prime: 712, Young: 398, Veteran: 313"

### Lines 83-97: One-Hot Encoding
```python
league_dummies = pd.get_dummies(df['Comp'], prefix='League')
df = pd.concat([df, league_dummies], axis=1)
position_dummies = pd.get_dummies(df['Position_Primary'], prefix='Position')
df = pd.concat([df, position_dummies], axis=1)
```
**WHAT IT DOES:** `get_dummies()` creates binary columns (0/1) for each category. Premier League player gets League_eng Premier League = 1, others = 0.
**SHOWS WHEN RUN:** "Created 5 league dummy variables: ['League_de Bundesliga', 'League_eng Premier League', ...]"

### Lines 99-106: Interaction Features
```python
df['Age_x_Goals'] = df['Age'] * df['Gls']
df['Minutes_x_Goals_per_90'] = df['Min'] * df['Goals_per_90']
```
**WHAT IT DOES:** Creates interaction terms - multiplies two features together. Captures combined effects like "young AND scores a lot".
**SHOWS WHEN RUN:** "Created 'Age_x_Goals' interaction feature"

### Lines 107-113: Log Transform
```python
df['Log_Market_Value'] = np.log1p(df['market_value_in_eur'])
df['Value_per_Goal'] = df['market_value_in_eur'] / (df['Gls'] + 1)
```
**WHAT IT DOES:** `np.log1p()` is log(1 + x), handles zeros safely. Log transform makes the skewed market values more normal. Value per goal is cost efficiency.
**SHOWS WHEN RUN:** "Created 'Log_Market_Value' feature (log-transformed target)"

### Lines 115-138: Handle Outliers
```python
df = df.replace([np.inf, -np.inf], np.nan)
for feature in engineered_features:
    p99 = df[feature].quantile(0.99)
    df[feature] = df[feature].clip(upper=p99)
```
**WHAT IT DOES:** Replaces infinity values with NaN. Then clips extreme outliers to the 99th percentile to prevent them from dominating regression.
**SHOWS WHEN RUN:** Nothing printed, just cleans data.

**PRODUCES:** `data/engineered_features.csv`

---

# SCRIPT 4: 04_exploratory_analysis.py

## LINE-BY-LINE BREAKDOWN

### Lines 22-44: Calculate Correlations
```python
correlations = {}
for feature in features_for_correlation:
    corr, p_value = stats.pearsonr(df[feature].fillna(0), df['market_value_in_eur'])
    correlations[feature] = {
        'correlation': corr,
        'p_value': p_value,
        'significant': p_value < 0.05
    }
corr_df = corr_df.sort_values('correlation', key=abs, ascending=False)
corr_df.to_csv('data/correlation_analysis.csv')
```
**WHAT IT DOES:** Calculates Pearson correlation coefficient and p-value between each feature and market value. Sorts by absolute correlation strength.
**SHOWS WHEN RUN:** Table of top 20 features with their correlations like "Gls: 0.42, xG: 0.41, Min: 0.38, Age: -0.15"

### Lines 46-67: Correlation Heatmap (Visualization 01)
```python
key_features = ['market_value_in_eur', 'Age', 'Gls', 'Ast', 'xG', 'xAG', ...]
corr_matrix = df[key_features].corr()
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.savefig('visualizations/01_correlation_heatmap.png', dpi=300)
```
**WHAT IT DOES:** `.corr()` computes correlation matrix between all pairs. Seaborn heatmap colors by correlation strength.
**GENERATES:** `visualizations/01_correlation_heatmap.png`
**EXPLAIN IN DEMO:** "Dark red = strong positive correlation, dark blue = strong negative. Notice Age has negative correlation with value - younger players worth more."

### Lines 69-89: Age vs Value Scatter (Visualization 02)
```python
for league, color in zip(leagues, colors):
    league_data = df[df['Comp'] == league]
    ax.scatter(league_data['Age'], league_data['market_value_in_eur'] / 1_000_000, ...)
plt.savefig('visualizations/02_age_vs_value.png', dpi=300)
```
**WHAT IT DOES:** Loops through each league, plots its players as scatter points with different colors. Divides by 1M for readable axis.
**GENERATES:** `visualizations/02_age_vs_value.png`
**EXPLAIN IN DEMO:** "Shows the inverted-U curve - value peaks around age 25-27 then declines. This is why I included Age_Squared."

### Lines 91-112: Goals vs Value Scatter (Visualization 03)
```python
for position, color in zip(positions, colors):
    pos_data = df[df['Position_Primary'] == position]
    ax.scatter(pos_data['Gls'], pos_data['market_value_in_eur'] / 1_000_000, ...)
plt.savefig('visualizations/03_goals_vs_value.png', dpi=300)
```
**WHAT IT DOES:** Same scatter plot logic but colored by position instead of league.
**GENERATES:** `visualizations/03_goals_vs_value.png`
**EXPLAIN IN DEMO:** "Forwards (FW) score more goals and tend to be more valuable. Goalkeepers (GK) clustered at 0 goals."

### Lines 114-126: Box Plot by League (Visualization 04)
```python
sns.boxplot(data=df, x='Comp', y='market_value_in_eur', ax=ax, palette='Set3')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x/1e6:.1f}M'))
plt.savefig('visualizations/04_value_by_league.png', dpi=300)
```
**WHAT IT DOES:** Box plot shows distribution (median, quartiles, outliers) of market values per league.
**GENERATES:** `visualizations/04_value_by_league.png`
**EXPLAIN IN DEMO:** "Premier League has highest median value and most expensive outliers (top stars)."

### Lines 128-148: Top 20 Players Bar Chart (Visualization 05)
```python
top_20 = df.nlargest(20, 'market_value_in_eur')
bars = ax.barh(range(len(top_20)), top_20['market_value_in_eur'] / 1_000_000, color=colors)
ax.set_yticklabels(top_20['Player'])
plt.savefig('visualizations/05_top_20_players.png', dpi=300)
```
**WHAT IT DOES:** `.nlargest()` gets top 20 by market value. Horizontal bar chart with player names.
**GENERATES:** `visualizations/05_top_20_players.png`
**EXPLAIN IN DEMO:** "Shows players like Haaland, Mbappé at top. Colored by league."

### Lines 150-179: Value Distribution Histograms (Visualization 06)
```python
ax1.hist(df['market_value_in_eur'] / 1_000_000, bins=50, ...)
ax1.axvline(mean_val, color='red', linestyle='--', label=f'Mean: {mean_val:.1f}M')
ax1.axvline(median_val, color='green', linestyle='--', label=f'Median: {median_val:.1f}M')
ax2.hist(df['Log_Market_Value'], bins=50, ...)
plt.savefig('visualizations/06_value_distribution.png', dpi=300)
```
**WHAT IT DOES:** Creates side-by-side histograms - original values (skewed) and log-transformed (more normal). Shows mean and median lines.
**GENERATES:** `visualizations/06_value_distribution.png`
**EXPLAIN IN DEMO:** "Left shows heavy right skew - most players under €10M, few superstars €100M+. Right is log-transformed, more normal distribution - better for linear regression."

### Lines 181-224: Summary Statistics
```python
league_stats = df.groupby('Comp').agg({...})
league_stats.to_csv('data/league_statistics.csv')
position_stats = df.groupby('Position_Primary').agg({...})
position_stats.to_csv('data/position_statistics.csv')
```
**WHAT IT DOES:** `.groupby().agg()` calculates multiple statistics per group - count, mean, median, etc.
**GENERATES:** `data/correlation_analysis.csv`, `data/league_statistics.csv`, `data/position_statistics.csv`

**PRODUCES:** 3 CSVs + 6 visualizations (01-06)

---

# SCRIPT 5: 05_pca_analysis.py

## LINE-BY-LINE BREAKDOWN

### Lines 29-36: Standardize Features
```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print(f"Mean of scaled features: {X_scaled.mean():.6f} (should be ~0)")
print(f"Std of scaled features: {X_scaled.std():.6f} (should be ~1)")
```
**WHAT IT DOES:** `StandardScaler` subtracts mean and divides by std, so all features have mean=0 and std=1. PCA requires this because it's sensitive to scale.
**SHOWS WHEN RUN:** "Mean: 0.000000, Std: 1.000000"

### Lines 38-56: Apply PCA
```python
pca = PCA(n_components=None)
X_pca = pca.fit_transform(X_scaled)
explained_variance = pca.explained_variance_ratio_
cumulative_variance = np.cumsum(explained_variance)
n_components_90 = np.argmax(cumulative_variance >= 0.90) + 1
```
**WHAT IT DOES:** Fits PCA with all components first. `explained_variance_ratio_` shows % variance each PC explains. `np.cumsum` calculates cumulative. `np.argmax` finds how many PCs needed for 90%.
**SHOWS WHEN RUN:** "PC1: 25.32%, PC2: 15.21%, PC3: 9.45%... Components needed for 90% variance: 8"

### Lines 58-85: Scree Plot (Visualization 07)
```python
ax1.bar(range(1, len(explained_variance) + 1), explained_variance * 100, ...)
ax2.plot(range(1, len(cumulative_variance) + 1), cumulative_variance * 100, marker='o')
ax2.axhline(y=90, color='green', linestyle='--', label='90% variance')
ax2.axhline(y=95, color='red', linestyle='--', label='95% variance')
plt.savefig('visualizations/07_pca_scree_plot.png', dpi=300)
```
**WHAT IT DOES:** Left: bar chart of individual variance per PC. Right: cumulative line plot with 90%/95% threshold lines.
**GENERATES:** `visualizations/07_pca_scree_plot.png`
**EXPLAIN IN DEMO:** "PC1 explains most variance, each subsequent PC explains less. About 8 PCs capture 90% of information from 35+ original features - that's dimensionality reduction."

### Lines 87-136: 2D PCA Plots (Visualizations 08-09)
```python
pca_df = pd.DataFrame({'PC1': X_pca[:, 0], 'PC2': X_pca[:, 1], 'League': df['Comp'], ...})
for league, color in zip(leagues, colors):
    ax.scatter(league_data['PC1'], league_data['PC2'], ...)
ax.set_xlabel(f'PC1 ({explained_variance[0]*100:.1f}% variance)')
plt.savefig('visualizations/08_pca_2d_by_league.png', dpi=300)
plt.savefig('visualizations/09_pca_2d_by_position.png', dpi=300)
```
**WHAT IT DOES:** Projects all players onto first 2 PCs and plots them, colored by league then by position.
**GENERATES:** `visualizations/08_pca_2d_by_league.png`, `visualizations/09_pca_2d_by_position.png`
**EXPLAIN IN DEMO:** "Each dot is a player in the reduced 2D space. Clustering by league/position shows PCA captures meaningful patterns."

### Lines 138-156: Component Loadings
```python
loadings = pca.components_.T * np.sqrt(pca.explained_variance_)
loadings_df = pd.DataFrame(loadings[:, :5], columns=[f'PC{i+1}' for i in range(5)], index=features_for_pca)
loadings_df.to_csv('data/pca_loadings.csv')
```
**WHAT IT DOES:** Loadings show how much each original feature contributes to each PC. Higher absolute value = more important.
**SHOWS WHEN RUN:** "PC1: Min (0.85), MP (0.82), Starts (0.78)..." - PC1 is mostly playing time features.

### Lines 182-196: Loadings Heatmap (Visualization 10)
```python
top_features_idx = loadings_df.abs().sum(axis=1).sort_values(ascending=False).head(20).index
sns.heatmap(loadings_top, annot=True, fmt='.2f', cmap='RdBu_r', center=0)
plt.savefig('visualizations/10_pca_loadings_heatmap.png', dpi=300)
```
**WHAT IT DOES:** Heatmap showing top 20 features' loadings on PC1-PC5. Red = positive loading, blue = negative.
**GENERATES:** `visualizations/10_pca_loadings_heatmap.png`
**EXPLAIN IN DEMO:** "This shows what each PC means. PC1 loads heavily on Min/MP - it's 'playing time'. PC2 loads on Goals/xG - it's 'attacking output'."

**PRODUCES:** `data/pca_features.csv`, `data/pca_loadings.csv`, `data/scaler.pkl`, `data/pca_model.pkl` + 4 visualizations (07-10)

---

# SCRIPT 6: 06_regression_models.py

## LINE-BY-LINE BREAKDOWN

### Lines 46-56: Train-Test Split
```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Training set: {X_train.shape[0]} samples (80%)")
print(f"Test set: {X_test.shape[0]} samples (20%)")
```
**WHAT IT DOES:** Splits data 80% training, 20% test. `random_state=42` ensures reproducibility.
**SHOWS WHEN RUN:** "Training set: 1138 samples, Test set: 285 samples"

### Lines 58-66: Standardize for Modeling
```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```
**WHAT IT DOES:** Fits scaler on training data only, then transforms both. Never fit on test data - that would be data leakage.
**SHOWS WHEN RUN:** "Training mean: 0.000000, Training std: 1.000000"

### Lines 68-103: Univariate Regression
```python
for feature in key_features:
    model = LinearRegression()
    model.fit(X_train_single, y_train)
    r2 = r2_score(y_test, y_pred)
univariate_df.to_csv('data/univariate_regression_results.csv')
```
**WHAT IT DOES:** Loops through key features, builds a separate model for each one alone, measures R².
**SHOWS WHEN RUN:** Table: "Gls: R²=0.18, xG: R²=0.17, Min: R²=0.14, Age: R²=0.02..."
**GENERATES:** `data/univariate_regression_results.csv`

### Lines 105-150: Multivariate Linear Regression
```python
model_multi = LinearRegression()
model_multi.fit(X_train_scaled, y_train)
train_r2 = r2_score(y_train, y_train_pred)
test_r2 = r2_score(y_test, y_test_pred)
overfitting_gap = train_r2 - test_r2
feature_importance.to_csv('data/feature_importance.csv')
```
**WHAT IT DOES:** Trains on all features combined. Checks overfitting by comparing train vs test R². Saves feature coefficients.
**SHOWS WHEN RUN:** "Training R²: 0.58, Test R²: 0.52, Overfitting gap: 0.06 - Good generalization"
**GENERATES:** `data/feature_importance.csv`

### Lines 152-200: Manual Gradient Descent
```python
def gradient_descent(X, y, learning_rate=0.01, n_iterations=1000):
    weights = np.zeros(n_features)
    for iteration in range(n_iterations):
        y_pred = np.dot(X, weights) + bias
        error = y_pred - y
        cost = (1 / n_samples) * np.sum(error ** 2)  # MSE
        dw = (2 / n_samples) * np.dot(X.T, error)     # Gradient
        weights = weights - learning_rate * dw        # Update
    return weights, bias, cost_history
```
**WHAT IT DOES:** Implements gradient descent from scratch. Calculates MSE cost, computes gradient (partial derivatives), updates weights by subtracting gradient × learning rate.
**SHOWS WHEN RUN:** "Iteration 0: MSE = 324,000,000,000... Iteration 900: MSE = 189,000,000,000" - cost decreasing.
**KEY DEMO POINT:** "This proves I understand the math - not just calling sklearn."

### Lines 202-210: Gradient Descent Plot (Visualization 11)
```python
plt.plot(cost_history, linewidth=2, color='blue')
plt.title('Gradient Descent Convergence')
plt.savefig('visualizations/11_gradient_descent_convergence.png', dpi=300)
```
**GENERATES:** `visualizations/11_gradient_descent_convergence.png`
**EXPLAIN IN DEMO:** "Shows MSE decreasing over 1000 iterations until convergence. Flattens out when optimal weights found."

### Lines 212-241: Polynomial Regression
```python
poly = PolynomialFeatures(degree=2, include_bias=False)
X_train_poly = poly.fit_transform(X_train_poly_subset)
model_poly = LinearRegression()
model_poly.fit(X_train_poly, y_train)
poly_r2 = r2_score(y_test, y_test_pred_poly)
```
**WHAT IT DOES:** Creates polynomial features (Age², Age×Goals, etc.) then fits linear regression on expanded features.
**SHOWS WHEN RUN:** "Original features: 4, Polynomial features: 14... R²: 0.54"

### Lines 242-271: Ridge and Lasso Regularization
```python
model_ridge = Ridge(alpha=1000.0)
model_ridge.fit(X_train_scaled, y_train)
model_lasso = Lasso(alpha=100.0)
model_lasso.fit(X_train_scaled, y_train)
non_zero_coefs = np.sum(model_lasso.coef_ != 0)
```
**WHAT IT DOES:** Ridge (L2) shrinks coefficients. Lasso (L1) can zero out coefficients entirely - automatic feature selection.
**SHOWS WHEN RUN:** "Ridge R²: 0.51, Lasso R²: 0.50, Lasso features selected: 12 out of 28"

### Lines 273-287: Cross-Validation
```python
cv_scores = cross_val_score(model_multi, X_train_scaled, y_train, cv=5, scoring='r2')
print(f"Mean R²: {cv_scores.mean():.4f}")
print(f"Std R²: {cv_scores.std():.4f}")
```
**WHAT IT DOES:** 5-fold CV trains on 4 folds, tests on 1, rotates 5 times. Gives robust performance estimate.
**SHOWS WHEN RUN:** "Fold scores: [0.48, 0.53, 0.55, 0.51, 0.49], Mean: 0.51, Std: 0.03"

### Lines 289-348: Model Comparison
```python
model_comparison = pd.DataFrame({
    'Model': ['Multivariate Linear', 'Gradient Descent', 'Polynomial', 'Ridge', 'Lasso'],
    'R2': [test_r2, gd_test_r2, poly_r2, ridge_r2, lasso_r2],
    ...
})
model_comparison.to_csv('data/model_comparison.csv')
```
**GENERATES:** `data/model_comparison.csv`, `visualizations/12_model_comparison.png`, `visualizations/13_predicted_vs_actual.png`, `data/predictions.csv`

**EXPLAIN VISUALIZATION 12:** "Bar charts comparing R², MSE, MAE across all 5 models. Polynomial has best R² around 0.54."

**EXPLAIN VISUALIZATION 13:** "Scatter of predicted vs actual values. Perfect model would be all points on the diagonal line. Spread shows prediction error."

**PRODUCES:** 5 CSVs + 3 visualizations (11-13)

---

# SCRIPT 7: 07_results_analysis.py

## LINE-BY-LINE BREAKDOWN

### Lines 28-64: Identify Undervalued Players
```python
predictions_full['Value_Difference'] = predictions_full['Predicted_Value'] - predictions_full['Actual_Value']
undervalued_all = predictions_full[predictions_full['Value_Difference'] > 0].copy()
undervalued_all = undervalued_all.sort_values('Value_Difference', ascending=False)
undervalued_all_display.to_csv('data/undervalued_players.csv')
```
**WHAT IT DOES:** Calculates difference (predicted - actual). Positive = model thinks player worth more than market = undervalued bargain.
**SHOWS WHEN RUN:** Top 20 undervalued players with actual vs predicted values.
**GENERATES:** `data/undervalued_players.csv`

### Lines 66-98: Identify Overvalued Players
```python
overvalued_all = predictions_full[predictions_full['Value_Difference'] < 0].copy()
overvalued_all = overvalued_all.sort_values('Value_Difference', ascending=True)
overvalued_all_display.to_csv('data/overvalued_players.csv')
```
**WHAT IT DOES:** Negative difference = market values player higher than model predicts = overvalued.
**SHOWS WHEN RUN:** Top 20 overvalued players.
**GENERATES:** `data/overvalued_players.csv`

### Lines 100-143: League Valuation Analysis
```python
league_analysis = predictions_full.groupby('Comp').agg({
    'Value_Difference': ['mean', 'median', 'std'],
    ...
})
league_analysis.to_csv('data/league_valuation_analysis.csv')
colors = ['green' if x > 0 else 'red' for x in avg_diff]
ax.bar(leagues, avg_diff, color=colors, ...)
plt.savefig('visualizations/14_league_valuation_analysis.png', dpi=300)
```
**WHAT IT DOES:** Groups by league, calculates average valuation difference. Green bar = league undervalues on average, red = overvalues.
**GENERATES:** `data/league_valuation_analysis.csv`, `visualizations/14_league_valuation_analysis.png`
**EXPLAIN IN DEMO:** "Shows which leagues tend to undervalue (green) or overvalue (red) players based on performance stats."

### Lines 193-214: Young Player Analysis
```python
young_players = predictions_full[predictions_full['Age'] < 23].copy()
young_undervalued = young_players.nlargest(15, 'Value_Ratio')
young_display.to_csv('data/young_undervalued_players.csv')
```
**WHAT IT DOES:** Filters to under-23 players, finds top 15 by value ratio (predicted/actual).
**SHOWS WHEN RUN:** "Top 15 undervalued young players" - good transfer targets.
**GENERATES:** `data/young_undervalued_players.csv`

### Lines 304-330: Final Visualization (Visualization 15)
```python
under = predictions_full[predictions_full['Value_Difference'] > 0]
over = predictions_full[predictions_full['Value_Difference'] < 0]
ax.scatter(under['Actual_Value']/1e6, under['Predicted_Value']/1e6, c='green', label='Undervalued')
ax.scatter(over['Actual_Value']/1e6, over['Predicted_Value']/1e6, c='red', label='Overvalued')
ax.plot([0, max_val], [0, max_val], 'k--', label='Perfect Prediction')
plt.savefig('visualizations/15_undervalued_vs_overvalued.png', dpi=300)
```
**GENERATES:** `visualizations/15_undervalued_vs_overvalued.png`
**EXPLAIN IN DEMO:** "Green dots above the line = undervalued (predicted > actual). Red dots below = overvalued. The dashed diagonal is perfect prediction."

**PRODUCES:** 6 CSVs + 2 visualizations (14-15) + `FINAL_SUMMARY_REPORT.txt`

---

# QUICK REFERENCE: WHAT GENERATES WHAT

| Script | CSVs Generated | Visualizations Generated |
|--------|----------------|-------------------------|
| 01 | None | None |
| 02 | `cleaned_data.csv` | None |
| 03 | `engineered_features.csv` | None |
| 04 | `correlation_analysis.csv`, `league_statistics.csv`, `position_statistics.csv` | 01-06 |
| 05 | `pca_features.csv`, `pca_loadings.csv` | 07-10 |
| 06 | `univariate_regression_results.csv`, `feature_importance.csv`, `model_comparison.csv`, `predictions.csv` | 11-13 |
| 07 | `undervalued_players.csv`, `overvalued_players.csv`, `young_undervalued_players.csv`, `league_valuation_analysis.csv`, `position_valuation_analysis.csv`, `age_valuation_analysis.csv` | 14-15 |

---

# IF ASKED QUESTIONS

**"Why did you change from sports betting prediction?"**
> "The prediction websites had dynamic URLs that changed every page load, plus anti-bot measures like CAPTCHAs. I couldn't reliably scrape the data. This project uses the same skills - data cleaning, feature engineering, regression - but with accessible Kaggle data."

**"What's your best model?"**
> "Polynomial regression with R² of about 0.54. It captures non-linear relationships like the age-value curve."

**"Why only 50% variance explained?"**
> "Market values depend on factors not in my data - contract length, injury history, international caps, social media following, agent relationships. These aren't in public performance stats."

**"What's the most important feature?"**
> "Goals has highest correlation with value. After that, xG (expected goals) and minutes played. Age is also important but negative - younger = more valuable."

