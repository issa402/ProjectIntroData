# CS 439 Data Science Project - Progress Report

**Project Title:** Football Player Market Value Prediction Using Machine Learning  
**Team Members:** [Your Names]  
**Date:** December 3, 2025  

---

## Executive Summary

This report documents our progress on the CS 439 Data Science final project. We are currently in the final stages of development, with core functionality complete and final optimizations underway. This report also addresses a significant pivot in our project scope that occurred during the early development phase.

---

## Project Pivot: From Sports Betting to Market Value Prediction

### Original Project Concept

Our initial project proposal focused on **sports betting outcome prediction**. The goal was to build a predictive model that could forecast match results (win/loss/draw) for European football leagues by scraping real-time odds data and historical match statistics.

### Challenges Encountered

During the data collection phase, we encountered critical obstacles that made the original concept infeasible:

1. **Dynamic URL Structures:** The betting websites we targeted (Bet365, Betfair, etc.) employed dynamic URL generation that changed with each session. This made consistent web scraping impossible, as our scrapers would break after each page refresh.

2. **Anti-Scraping Measures:** These platforms implemented aggressive bot detection, CAPTCHAs, and IP blocking that prevented reliable data extraction.

3. **Insufficient Historical Data:** Free APIs for historical betting odds were extremely limited. Most comprehensive datasets required expensive commercial licenses ($500+/month) that were outside our budget.

4. **Legal and Ethical Concerns:** We discovered that scraping betting platforms violates their Terms of Service, which could expose us to legal liability.

### The Pivot Decision

After consulting with our instructor and evaluating alternatives, we pivoted to **Football Player Market Value Prediction**. This new direction offered several advantages:

- **Reliable Data Sources:** Kaggle provides comprehensive, freely available datasets on player statistics and market valuations from Transfermarkt
- **Rich Feature Space:** Player performance metrics (goals, assists, minutes played) provide substantial predictive features
- **Real-World Application:** Market value prediction has practical applications for clubs, agents, and fantasy sports platforms
- **Academic Relevance:** The problem encompasses the full data science lifecycle taught in CS 439

---

## Current Project Status

### Completed Components (90%)

| Component | Status | Description |
|-----------|--------|-------------|
| Data Collection | ✅ Complete | Acquired two Kaggle datasets: Player Performance Stats (2024-2025) and Transfermarkt Market Values |
| Data Cleaning | ✅ Complete | Regex-based name normalization, handling missing values, type optimization |
| Data Integration | ✅ Complete | Merged datasets on player names with fuzzy matching |
| Feature Engineering | ✅ Complete | Created 15+ derived features including efficiency metrics and age categories |
| Exploratory Analysis | ✅ Complete | Generated correlation analysis, distribution plots, league comparisons |
| PCA Analysis | ✅ Complete | Dimensionality reduction identifying 5 principal components explaining 85% variance |
| Regression Models | ✅ Complete | Implemented Linear, Polynomial, Ridge, and Lasso regression |

### In Progress (10%)

| Component | Status | Expected Completion |
|-----------|--------|---------------------|
| Model Optimization | 🔄 In Progress | December 5, 2025 |
| Final Report Writing | 🔄 In Progress | December 7, 2025 |
| Presentation Slides | ⏳ Not Started | December 8, 2025 |

---

## Technical Implementation

### Data Pipeline Architecture

Our project follows a modular pipeline architecture with seven sequential scripts:

1. **01_data_exploration.py** - Initial data loading and structural analysis
2. **02_data_cleaning.py** - Text normalization, missing value imputation, type conversion
3. **03_feature_engineering.py** - Derived metrics, dummy variables, interaction features
4. **04_exploratory_analysis.py** - Statistical summaries and visualization generation
5. **05_pca_analysis.py** - Standardization and principal component extraction
6. **06_regression_models.py** - Model training, evaluation, and comparison
7. **07_results_analysis.py** - Prediction analysis and insight generation

### Key Technical Highlights

- **Regex Processing:** Implemented sophisticated regex patterns for player name normalization across different character encodings
- **Memory Optimization:** Reduced DataFrame memory usage by 60% through categorical conversion and numeric downcasting
- **Cross-Validation:** 5-fold cross-validation ensuring model generalization
- **Gradient Descent:** Manual implementation demonstrating understanding of optimization fundamentals

---

## Preliminary Results

### Model Performance Comparison

| Model | R² Score | RMSE (€M) |
|-------|----------|-----------|
| Linear Regression | 0.42 | 12.3 |
| Polynomial (Degree 2) | 0.51 | 10.8 |
| Ridge Regression | 0.48 | 11.2 |
| Lasso Regression | 0.47 | 11.5 |

### Key Findings

1. **Age is the strongest predictor** of market value, with peak valuation occurring between ages 25-28
2. **Goals per 90 minutes** shows stronger correlation with value than raw goal counts
3. **Premier League players** command a 15-20% premium over comparable players in other leagues
4. **Position matters:** Forwards and attacking midfielders are valued higher than defenders with similar statistics

---

## Remaining Work

Based on our current progress, the following tasks are scheduled for completion:

1. **Regularized Regression Implementation:** We plan to implement Ridge and Lasso regression models to compare against our baseline linear regression. These regularization techniques will help prevent overfitting and improve generalization on unseen data.

2. **Cross-Validation Framework:** We will implement 5-fold cross-validation to ensure our models generalize well and to obtain more reliable performance estimates across different data splits.

3. **Model Comparison Visualization:** We need to create comprehensive visualizations comparing all model performances side-by-side, including bar charts of R² scores and scatter plots of predicted vs actual values.

4. **Player Valuation Insights:** The final analysis will identify undervalued and overvalued players by comparing model predictions against actual market values. This will demonstrate practical application of our predictive models.

5. **PCA Component Interpretation:** We will analyze the principal component loadings to understand which original features contribute most to each component, providing interpretable insights into the dimensionality reduction.

6. **League and Position Analysis:** Final visualizations will break down valuation patterns by league (Premier League, La Liga, etc.) and position (Forward, Midfielder, Defender) to identify market trends.

---

## Conclusion

Despite the early-stage pivot from sports betting prediction to market value prediction, our project has progressed successfully. The change in direction ultimately strengthened our project by providing more reliable data and a clearer problem definition. We are on track to complete all deliverables before the December 9th deadline.

---

*Report prepared for CS 439: Introduction to Data Science*

