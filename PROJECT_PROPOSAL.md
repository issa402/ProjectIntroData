# CS 439 Data Science Project Proposal

**Project Title:** Predicting Player Performance and Market Value in Europe's Top 5 Football Leagues Using Machine Learning

**Student Name:** [Your Name Here]  
**NetID:** [Your NetID Here]  
**Date:** November 13, 2025

---

## 1. PROJECT DEFINITION

### Problem Statement
The global football transfer market is valued at over €7 billion annually, yet player valuations remain highly subjective and inconsistent across leagues. Our project aims to answer: **Can we predict a player's market value and performance metrics using statistical data from Europe's top 5 leagues (Premier League, La Liga, Serie A, Bundesliga, Ligue 1)?**

### Strategic Aspects
This project addresses three key strategic questions:
1. Which performance statistics most strongly correlate with player market value?
2. Do certain leagues systematically overvalue or undervalue players compared to their statistical output?
3. Can we identify undervalued players who perform well statistically but have lower market values?

### Connection to Course Lectures
This project directly applies concepts from multiple course lectures:

- **Regex (Lecture 4.1):** Clean and standardize player names, extract nationality codes, parse position data
- **Linear Regression (Lectures 9.1, 9.2):** Build univariate and multivariate models to predict market value from performance stats
- **Gradient Descent (Lecture 9.2):** Manually implement optimization to minimize MSE in our regression models
- **Feature Engineering (Lecture 9.2):** Create derived metrics like goals per 90 minutes, assist ratios, and form indicators
- **Probability & Correlation (Lecture 7.1):** Analyze Pearson correlation coefficients between stats and market value
- **SVD/PCA (Lecture 6.2):** Reduce 250+ features to principal components for dimensionality reduction
- **Data Visualization (Lecture 5.1):** Create scatter plots, bar charts, and heatmaps to compare leagues and positions
- **Pandas Optimization (Lecture 3.2):** Use groupby operations, memory optimization, and efficient data types
- **Model Complexity (Lecture 10.1):** Address overfitting through train-test splits and regularization

---

## 2. NOVELTY AND IMPORTANCE

### Why This Project Matters
Player valuation drives billions in transfer spending, yet clubs often overpay for players or miss hidden gems. Data-driven valuation models can:
- Help clubs identify undervalued talent
- Provide objective benchmarks for negotiations
- Enable fantasy football and betting market predictions
- Reveal systematic biases in how different leagues value players

### Why We're Excited
As a football fan, I'm fascinated by the disconnect between player performance and market value. Why does a player scoring 15 goals in Serie A cost €30M while a similar player in the Premier League costs €60M? This project lets me quantify these patterns using real data.

### Going Beyond Typical Kaggle Projects
Most Kaggle football projects focus on match outcome prediction. Our project is unique because:
1. **Multi-dataset integration:** We merge performance statistics with market valuations from two separate sources
2. **Custom feature engineering:** We create efficiency metrics (goals per 90 min, defensive actions per touch) not present in raw data
3. **League-specific analysis:** We build separate models for each league to identify valuation patterns
4. **Position-aware modeling:** Strikers and defenders have different value drivers, which we account for

### Prior Related Work
- **Transfermarkt's algorithm:** Uses age, position, and recent performance but lacks transparency
- **CIES Football Observatory:** Publishes valuations but doesn't reveal methodology
- **Academic papers:** Focus on match prediction rather than player valuation
- **Our contribution:** Open, reproducible analysis with interpretable features and league comparisons

---

## 3. PLAN

### 3.1 Data Sources

We will use two publicly available datasets from Kaggle (total size: ~27 MB, well under the 50 MB limit):

**Dataset 1: Football Players Stats (2024-2025)**
- **Source:** Kaggle (https://www.kaggle.com/datasets/hubertsidorowicz/football-players-stats-2024-2025)
- **Size:** 2.5 MB
- **Content:** 2,854 players from top 5 European leagues with 165 statistical columns
- **Features:** Goals, assists, expected goals (xG), tackles, passes, touches, minutes played, age, position, league
- **Update frequency:** Weekly (automatically updated from FBref)
- **License:** MIT (free to use)
- **Confirmed:** ✅ Downloaded and verified (2,854 players across 5 leagues)

**Dataset 2: Football Data from Transfermarkt**
- **Source:** Kaggle (https://www.kaggle.com/datasets/davidcariboo/player-scores)
- **Size:** 25 MB (filtered from 172 MB for top 5 leagues)
- **Content:** 32,601 players with 496,606 market valuations
- **Features:** Market value (€), player age, club, competition, historical value trends
- **Update frequency:** Weekly (automatically scraped from Transfermarkt)
- **License:** CC0 Public Domain (free to use)
- **Confirmed:** ✅ Downloaded and verified (496K valuations available)

**Data Acquisition Method:**
- Direct download from Kaggle using `kagglehub` Python library (no web scraping required)
- Both datasets are pre-cleaned and structured
- No API keys or authentication needed beyond free Kaggle account

### 3.2 Data Processing Pipeline

**Step 1: Data Collection & Loading**
- Download CSV files from Kaggle using automated script
- Load into Pandas DataFrames
- Inspect data structure and dimensions

**Step 2: Data Cleaning with Regex**
- Use regex to standardize player names (remove accents, extra spaces)
- Extract nationality codes from mixed text fields (e.g., "eng ENG" → "ENG")
- Parse position data (e.g., "FW, MF" → separate columns)
- Clean club names for consistent merging

**Step 3: Data Integration**
- Merge performance stats with market valuations on player name + club
- Filter to top 5 leagues only (Premier League, La Liga, Serie A, Bundesliga, Ligue 1)
- Handle missing values: remove rows if <5% of data, otherwise impute with median
- Remove goalkeeper-specific columns for outfield players (reduces missing data from 2,642 to <100)

**Step 4: Data Transformation**
- Convert to tidy format (one row per player-season observation)
- Optimize memory: use int16 for counts, float32 for ratios, category for leagues
- Create train-test split (80/20)

### 3.3 Models and Techniques

**Exploratory Data Analysis:**
1. **Correlation analysis:** Calculate Pearson coefficients between all stats and market value
2. **Visualization:**
   - Scatter plots: Age vs Value, Goals vs Value (by league)
   - Bar charts: Top 20 players by position
   - Heatmaps: Correlation matrices
   - Box plots: Value distribution by league

**Feature Engineering:**
Create derived features to capture efficiency and form:
- Goals per 90 minutes played
- Assists per 90 minutes
- Expected goals (xG) per shot
- Defensive actions per touch
- Age groups (Young <23, Prime 23-29, Veteran 30+)
- League dummy variables (one-hot encoding)
- Position dummy variables (FW, MF, DF, GK)

**Dimensionality Reduction:**
- Apply PCA to reduce 165 features to 10-15 principal components
- Use SVD to identify key performance dimensions
- Analyze variance explained by each component
- Visualize players in 2D principal component space

**Regression Models:**
1. **Univariate Linear Regression:** Predict market value from single features (goals, assists, age)
2. **Multivariate Linear Regression:** Predict market value from multiple features
3. **Polynomial Regression:** Capture non-linear age effects (peak value at 26-28)
4. **Gradient Descent Implementation:** Manually optimize model parameters to minimize MSE

**Model Evaluation:**
- R² score (target: >0.70)
- Mean Squared Error (MSE)
- Mean Absolute Error (MAE)
- K-fold cross-validation (k=5)
- Regularization to prevent overfitting

### 3.4 Implementation Timeline

**Week 1 (Nov 13-20):**
- ✅ Download and load datasets (COMPLETE)
- ✅ Data exploration (COMPLETE)
- Data cleaning with regex
- Merge datasets and filter to top 5 leagues

**Week 2 (Nov 21-28):**
- Feature engineering (efficiency metrics, age groups)
- Correlation analysis
- PCA/dimensionality reduction
- Identify top features correlated with value

**Week 3 (Nov 29 - Dec 5):**
- Build univariate and multivariate regression models
- Implement gradient descent manually
- Model evaluation (R², MSE, cross-validation)
- League-specific and position-specific analysis

**Week 4 (Dec 6-9):**
- Final report writing
- Create demo video (10-15 min)
- Prepare final visualizations
- Package code and data for submission

### 3.5 Evaluation Metrics

**Success Criteria:**
1. **Quantitative:**
   - R² score > 0.70 for market value prediction
   - MSE < 10% of mean market value
   - Identify top 5 features driving value with statistical significance

2. **Qualitative:**
   - Clear visualizations showing league differences
   - Actionable insights (which leagues undervalue players?)
   - Position-specific models that make intuitive sense

**Testing Approach:**
- Train on 80% of data, test on 20% held-out set
- Validate that model generalizes to unseen players
- Compare predictions to actual market values
- Analyze residuals to identify systematic errors

---

## 4. EXPECTED OUTCOMES

### Hypotheses to Test
1. Goals and assists will strongly correlate with market value (r > 0.6)
2. Age has a non-linear (quadratic) effect, peaking at 26-28 years
3. Premier League players are overvalued compared to other leagues for similar stats
4. Attacking stats (goals, assists) matter more for value than defensive stats (tackles, interceptions)
5. Expected goals (xG) is a better predictor than actual goals (accounts for luck)

### Deliverables
1. **Predictive Model:** Regression model predicting market value with R² > 0.70
2. **Feature Importance Ranking:** Top 10 stats that drive player value
3. **League Comparison:** Analysis showing which leagues over/undervalue players
4. **Position Analysis:** Separate models for strikers, midfielders, defenders
5. **Interactive Visualizations:** Scatter plots, heatmaps, and bar charts
6. **Undervalued Players List:** Top 20 players with high performance but low market value

### Potential Insights
- "Serie A defenders are undervalued by 30% compared to Premier League defenders with similar stats"
- "Expected goals (xG) predicts value 15% better than actual goals"
- "Players aged 27 have the highest value-to-performance ratio"

---

## 5. TOOLS AND TECHNOLOGIES

**Programming Language:** Python 3.12

**Libraries:**
- **Data Processing:** Pandas, NumPy, Regex (re)
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn (LinearRegression, PCA, train_test_split)
- **Statistical Analysis:** SciPy (correlation, statistical tests)
- **Data Download:** kagglehub

**Development Environment:** Python virtual environment with Jupyter-style execution

---

## 6. CITATIONS

[1] Hubert Sidorowicz. "Football Players Stats (2024-2025)." Kaggle, 2024. https://www.kaggle.com/datasets/hubertsidorowicz/football-players-stats-2024-2025

[2] David Cariboo. "Football Data from Transfermarkt." Kaggle, 2024. https://www.kaggle.com/datasets/davidcariboo/player-scores

[3] FBref. "Football Statistics and History." Sports Reference, 2024. https://fbref.com/

[4] Transfermarkt. "Football Transfers, Rumours, Market Values and News." 2024. https://www.transfermarkt.com/

[5] Course Lecture Notes: CS 439 Introduction to Data Science, Fall 2025.

---

**END OF PROPOSAL**


