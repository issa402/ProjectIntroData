# DEMO VIDEO SCRIPT (10-15 minutes)

## SETUP BEFORE RECORDING
- Have VS Code open with ProjectIntroData folder
- Have terminal ready
- Delete data/ and visualizations/ folders so outputs generate fresh
- Have finalreport.pdf open in another tab

---

## PART 1: INTRODUCTION (1-2 min)

**SAY:**
"Hi, my name is Isaac and this is my CS 439 final project: Football Player Market Value Prediction Using Machine Learning.

The goal of this project is to predict how much a professional football player is worth in euros based on their performance statistics. Clubs spend billions on transfers but valuations are often subjective. I wanted to see if data science could make this more objective.

I'm using two Kaggle datasets - one with player performance stats like goals, assists, minutes played, and another with market valuations from Transfermarkt. The project covers the entire data science lifecycle from data collection through model deployment.

This is a solo project - I completed all components myself."

**SHOW:** Title slide or the finalreport.pdf first page

---

## PART 2: DATA PIPELINE OVERVIEW (1 min)

**SAY:**
"Let me walk through the project structure. I have 7 Python scripts that run sequentially, each handling a different stage of the data science pipeline."

**SHOW:** File list in VS Code (01 through 07 files)

**SAY:**
"Script 1 is data exploration, 2 is cleaning, 3 is feature engineering, 4 is exploratory analysis, 5 is PCA dimensionality reduction, 6 is regression modeling, and 7 is results analysis. Let me run through each one."

---

## PART 3: DATA DOWNLOAD & EXPLORATION (2.5 min)

**SHOW:** Open `download_datasets.py` in VS Code

**SAY:**
"Let me first explain how I'm accessing the data. I'm using Kaggle, which is a platform that hosts public datasets for data science. Instead of manually downloading CSV files, I use the KaggleHub API to programmatically download them.

Looking at line 1, I import kagglehub - this is the library that connects to Kaggle's servers.

On line 5, this is the key line: `kagglehub.dataset_download` with the dataset identifier `mexwell/football-players-stats-2024-2025`. This downloads the first dataset containing player performance statistics - goals, assists, minutes played, all the on-field metrics.

On line 16, I download the second dataset: `davidcariboo/player-scores` which contains market valuations from Transfermarkt.

Lines 29 through 31 save the local file paths to `dataset_paths.txt`. This is important because KaggleHub caches datasets in a system folder, and I need to know where those files are so my other scripts can load them.

This approach is fully reproducible - anyone with Kaggle credentials can run this script and get the exact same datasets I used."

**RUN:** `python download_datasets.py`

**SHOW:** Terminal output showing datasets downloaded with file sizes

**SAY:**
"You can see both datasets downloaded successfully. Dataset 1 has the player stats CSV, Dataset 2 has multiple files including the players.csv with market values. The paths are now saved to dataset_paths.txt."

**SHOW:** Open `dataset_paths.txt` briefly to show the cached paths

---

**SHOW:** Open `01_data_exploration.py` in VS Code, scroll to lines 14-17

**SAY:**
"Now in script 01, on lines 14 through 17, I read that dataset_paths.txt file to get the paths where Kaggle cached the data. Line 16 extracts the first dataset path, line 17 extracts the second. This is how the pipeline connects - download script saves paths, exploration script reads them."

**RUN:** `python 01_data_exploration.py`

**SAY:**
"Script 1 explores the raw data. I'm loading two datasets - player stats with about 2500 players and 30+ columns, and market values with over 10,000 players. I check data types, missing values, and basic statistics. You can see the shape of each dataset and the columns available."

**SHOW:** Terminal output showing dataset shapes, columns, dtypes

---

## PART 4: DATA CLEANING (2 min)

**RUN:** `python 02_data_cleaning.py`

**SAY:**
"Data cleaning was one of the hardest parts. The two datasets use different name formats - one might say João Félix with accents, the other says Joao Felix without. I use regex to normalize names, strip special characters, and standardize formats so I can merge the datasets.

I also extract nationality codes that were embedded in name strings, standardize position labels - like combining Centre-Forward, CF, and Striker into just Forward - and convert market values from strings like 50M euros into actual numbers.

Memory optimization reduces the dataset size by about 60% by converting strings to categoricals and downcasting numeric types. This is a technique from the Pandas lectures."

**SHOW:** Terminal output, especially the memory reduction stats

---

## PART 5: FEATURE ENGINEERING (1.5 min)

**RUN:** `python 03_feature_engineering.py`

**SAY:**
"Raw stats like total goals don't tell the whole story. A player with 10 goals in 3000 minutes is different from one with 10 goals in 1000 minutes. So I create per-90-minute metrics - goals per 90, assists per 90, shots per 90.

I also create efficiency ratios like shot conversion rate and pass completion percentage. Age features include age-squared to capture the non-linear relationship - players peak around 27 then decline. One-hot encoding converts categorical variables like league and position into binary columns.

The final engineered dataset has over 35 features."

**SHOW:** Output showing new features created

---

## PART 6: EXPLORATORY ANALYSIS (1.5 min)

**RUN:** `python 04_exploratory_analysis.py`

**SAY:**
"Now I explore relationships in the data. The correlation heatmap shows which features relate to market value. Goals and expected goals have strong positive correlation. Age has negative correlation - younger players are worth more.

The scatter plots show the age-value relationship is curved, not linear - this is why polynomial regression will outperform linear. The distribution of market values is heavily right-skewed with most players worth under 10 million but a few superstars worth over 100 million."

**SHOW:** Open visualizations folder, show:
- 01_correlation_heatmap.png
- 03_age_value_scatter.png  
- 02_value_distribution.png

---

## PART 7: PCA ANALYSIS (1.5 min)

**RUN:** `python 05_pca_analysis.py`

**SAY:**
"With 35 features, many are correlated with each other. PCA finds the principal components that capture the most variance. The scree plot shows I need about 8-10 components to capture 90% of the variance from all 35 original features.

Looking at the loadings, PC1 is mostly playing time - minutes and matches. PC2 is attacking output - goals and expected goals. PC3 captures age effects. This makes intuitive sense.

The 2D projections show players clustered by position - forwards separate from defenders - which means PCA is capturing meaningful patterns."

**SHOW:**
- 07_pca_scree_plot.png
- 10_pca_loadings_heatmap.png
- 09_pca_2d_by_position.png

---

## PART 8: REGRESSION MODELING - THIS IS KEY (2.5 min)

**RUN:** `python 06_regression_models.py`

**SAY:**
"This is where the main modeling happens. I split data 80-20 for train-test. The test set is never seen during training.

**FAILURE 1:** I started with simple linear regression. R-squared was only about 0.35 on test data. The model was underfitting because the age-value relationship is curved, not linear. Linear regression can't capture that.

**FAILURE 2:** I tried adding all 35 features to linear regression. Training R-squared jumped to 0.65 but test R-squared was only 0.40. This 25-point gap shows overfitting - the model memorized training data but couldn't generalize.

**FAILURE 3:** I applied Lasso regularization to reduce overfitting. But with alpha too high, Lasso zeroed out important features like goals per 90. I had to tune alpha carefully.

**FAILURE 4:** Using only 5 principal components dropped R-squared to 0.38. Too much information was lost. I had to use 15 components to maintain accuracy.

**SUCCESS:** Polynomial regression with degree 2 achieved R-squared of 0.54. Adding squared terms like age-squared captured the non-linear patterns. This was my best model.

I also implemented gradient descent from scratch to show I understand the optimization math, not just calling sklearn functions. You can see the loss decreasing over 1000 iterations until convergence."

**SHOW:**
- 11_gradient_descent_convergence.png
- 12_model_comparison.png (bar chart comparing R² of different models)
- 13_predicted_vs_actual.png

---

## PART 9: RESULTS ANALYSIS (1.5 min)

**RUN:** `python 07_results_analysis.py`

**SAY:**
"Finally I analyze the predictions. By comparing predicted value to actual value, I identify undervalued and overvalued players.

Undervalued players have predicted value higher than actual - these are bargains. They're typically young players with strong per-90 stats but limited minutes, or players in less visible leagues.

Overvalued players have actual value higher than predicted - they're overpriced. These tend to be established stars whose brand value exceeds their on-field performance, or recent expensive signings.

The league analysis shows Premier League players are valued 15-20% higher than equivalent players elsewhere - that's the TV money premium."

**SHOW:**
- 14_value_analysis.png or 15_undervalued_players.png
- Open undervalued_players.csv and overvalued_players.csv briefly

---

## PART 10: WHAT I LEARNED (1 min)

**SAY:**
"What did I learn from this project?

First, data cleaning takes longer than modeling. Matching player names across datasets was harder than building the regression models.

Second, simple models fail for a reason. Linear regression underfitting taught me to look at scatter plots first - if the relationship is curved, use polynomial features.

Third, more features isn't always better. The overfitting gap showed me why regularization and cross-validation matter.

Fourth, about 50% of market value comes from factors not in my data - injuries, contracts, social media following, agent relationships. No model can capture everything.

Fifth, the original project failed completely. I spent 3 weeks trying to scrape prediction websites before pivoting. Dynamic URLs, CAPTCHAs, and anti-bot measures made it impossible. That failure taught me to verify data availability before committing to a project."

---

## PART 11: CONCLUSION (30 sec)

**SAY:**
"In conclusion, I built an end-to-end machine learning pipeline that predicts football player market values with 54% accuracy. The project covers data collection, cleaning, feature engineering, dimensionality reduction, multiple regression approaches, and result interpretation.

The key insight is that polynomial regression outperforms linear models because player valuation has non-linear relationships with age and performance metrics.

Thank you for watching."

**SHOW:** Final slide or scroll through visualizations folder showing all 15 generated plots

---

## RECORDING TIPS
- Speak clearly and at moderate pace
- Keep terminal visible when running scripts
- Pause briefly to let outputs appear before explaining
- Have visualizations folder open in separate window for quick access
- Total time target: 12-13 minutes (leaves buffer under 15 min limit)

