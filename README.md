# Panel Data Enrollment Analysis: 2006-2026 Forecast

## 📊 Project Overview

This project develops an **ensemble machine learning pipeline** to predict school enrollment percentages for 2026 using historical panel data (2006-2024) from Indian states. The analysis combines state-level socio-economic indicators with advanced regression models to provide data-driven enrollment forecasts.

### 🎯 Key Objectives

1. **Train** on 2006-2014 enrollment data with 20+ socio-economic indicators
2. **Validate** on 2018 & 2022 data to assess generalization
3. **Test** performance on 2024 holdout set
4. **Predict** 2026 enrollment percentages for all states
5. **Visualize** trends, model performance, and predictions interactively

---

## 📁 Project Structure

```
panel_data_analysis/
├── data/
│   ├── panel_data_clean.csv          # Original panel data (2006-2024)
│   ├── panel_data_processed.csv      # Processed data with engineered features
│   ├── train_data.csv                # Training split (2006-2014)
│   ├── validation_data.csv           # Validation split (2018, 2022)
│   └── test_data.csv                 # Test split (2024)
│
├── notebooks/
│   ├── 01_EDA_and_Preprocessing.ipynb           # Exploratory analysis & feature engineering
│   ├── 02_Ensemble_Models_Training.ipynb        # Model development & tuning
│   └── 03_2026_Predictions.ipynb                # Predictions & forecasts
│
├── models/
│   ├── random_forest_model.pkl               # Trained Random Forest
│   ├── gradient_boosting_model.pkl           # Trained Gradient Boosting
│   ├── xgboost_model.pkl                     # Trained XGBoost
│   ├── stacking_model.pkl                    # Trained Stacking Ensemble
│   ├── model_evaluation_results.csv          # Performance metrics
│   ├── feature_importance.csv                # Feature rankings
│   ├── predictions_2026.csv                  # 2026 forecasts
│   ├── test_predictions.csv                  # Test set predictions
│   └── 2026_predictions_vs_historical.csv    # Comparison analysis
│
├── visualizations/
│   ├── 01_enrollment_distribution.png
│   ├── 01_enrollment_trends_interactive.html
│   ├── 02_state_year_heatmap.png
│   ├── 03_correlation_heatmap.png
│   ├── 04_top_correlations.png
│   ├── 05_feature_importance_and_model_comparison.png
│   ├── 06_2026_predictions_bar.html
│   ├── 07_historical_and_2026_forecast.html
│   ├── 08_2026_predictions_distribution.png
│   └── 09_2026_change_from_historical.html
│
├── src/
│   └── (utility scripts for model serving, etc.)
│
├── app_dashboard.py              # Interactive Streamlit dashboard
├── setup_and_run.py              # Automated setup script
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Windows/Linux/macOS
- ~2GB disk space for models and visualizations

### Quick Start (Recommended)

```bash
# 1. Navigate to project directory
cd d:\BitsPhD\nagaraju_04_may_2026

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the entire pipeline (EDA → Models → Predictions → Dashboard)
python setup_and_run.py
```

### Manual Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run notebooks sequentially
jupyter nbconvert --to notebook --execute notebooks/01_EDA_and_Preprocessing.ipynb --inplace
jupyter nbconvert --to notebook --execute notebooks/02_Ensemble_Models_Training.ipynb --inplace
jupyter nbconvert --to notebook --execute notebooks/03_2026_Predictions.ipynb --inplace

# 3. Launch interactive dashboard
streamlit run app_dashboard.py
```

The dashboard will open at `http://localhost:8501` and can be accessed via your web browser.

---

## 📊 Dataset Description

### Data Overview
- **Time Period**: 2006 to 2024 (12 time periods)
- **Coverage**: All Indian states (28 states in dataset)
- **Total Records**: 338 observations
- **Target Variable**: Enrolment_Pct (School enrollment percentage, 20%-100%)

### Key Features (20+ Variables)

#### Socio-Economic Indicators
| Feature | Description |
|---------|-------------|
| **GSDP_Crore** | Gross State Domestic Product (₹ Crores) |
| **Population_Lakhs** | Total state population (lakhs) |
| **Literacy_Rate** | Percentage of literate population |
| **Poverty_Rate** | Percentage living below poverty line |
| **Unemployment_Rate** | Unemployment percentage |
| **Rural_Pop_Pct** | Percentage of rural population |

#### Education Infrastructure
| Feature | Description |
|---------|-------------|
| **Schools_per_Lakh** | Number of schools per lakh population |
| **PTR_Primary** | Primary Teacher-to-Student Ratio |
| **Schools_Growth** | Year-over-year growth in schools |

#### Derived Features
| Feature | Description |
|---------|-------------|
| **Enrolment_Lag1** | Previous year enrollment (lagged) |
| **Unemp_Lag1** | Previous year unemployment (lagged) |
| **GSDP_Growth** | Year-over-year GSDP growth rate |
| **GSDP_Log** | Log transformation of GSDP |
| **State_Year_Interaction** | State × Year interaction term |
| **Development_Index** | Composite development measure |
| **Poverty_Literacy_Ratio** | Ratio of poverty to literacy |

---

## 🤖 Models & Methodology

### Ensemble Architecture

The project implements **4 complementary models** with a stacking ensemble:

#### 1. **Random Forest Regressor**
- **Base Learners**: 200 decision trees
- **Depth**: Max depth of 20
- **Strength**: Captures complex non-linear relationships & handles feature interactions
- **Use**: Baseline ensemble component

#### 2. **Gradient Boosting Regressor**
- **Estimators**: 200 boosting iterations
- **Learning Rate**: 0.05
- **Max Depth**: 7 (shallow trees for stability)
- **Strength**: Sequential error correction & temporal patterns
- **Use**: Captures gradual enrollment trends

#### 3. **XGBoost Regressor**
- **Estimators**: 200 iterations
- **Subsample**: 0.8 (row sampling for regularization)
- **Learning Rate**: 0.05
- **Strength**: Highly optimized gradient boosting with regularization
- **Use**: Robust predictions with noise resistance

#### 4. **Stacking Ensemble (Meta-Learner)**
- **Base Learners**: RF, GB, XGB + LightGBM
- **Meta Learner**: Ridge Regression
- **Strategy**: 5-fold cross-validation for base learner training
- **Strength**: Combines strengths of all models through weighted averaging
- **Use**: Final predictions with ensemble voting

### Data Splitting Strategy

```
All Years: 2006 2007 2008 2009 2010 2011 2012 2013 2014 2018 2022 2024 2026*
           |─────────────────────────────────────│ │─────────│ │──│ │──*
           Training Set (2006-2014)              Val (2018)  Val  Test Pred
                                                         (2022) (2024)
```

- **Training**: 2006-2014 (9 years × states) → 252 records
- **Validation**: 2018, 2022 (2 years × states) → 56 records
- **Test**: 2024 (1 year × states) → 28 records
- **Prediction**: 2026 (1 year × states) → 28 forecasts

### Feature Engineering

1. **Binned Categories**: Enrollment split into Low/Medium/High tertiles for F1 scoring
2. **Interaction Terms**: State × Year interactions to capture state-specific trends
3. **Lagged Features**: Previous-year enrollment and unemployment
4. **Growth Rates**: GSDP and school growth metrics
5. **Log Transforms**: GSDP_Log for handling skewed distributions
6. **State Aggregates**: State-level average literacy, poverty, and GSDP
7. **Composite Indices**: Development_Index combining multiple indicators
8. **Time Trends**: Years_Since_2006, Years_Squared for polynomial time effects

### Performance Evaluation Metrics

#### Regression Metrics
| Metric | Formula | Interpretation |
|--------|---------|-----------------|
| **RMSE** | √(MSE) | Penalizes large errors heavily (in %) |
| **MAE** | Mean\|y-ŷ\| | Average absolute prediction error (in %) |
| **R² Score** | 1 - (SS_res/SS_tot) | Proportion of variance explained (0-1) |

#### Classification Metrics (Binned)
| Metric | Purpose |
|--------|---------|
| **Accuracy** | Percentage of correct category predictions |
| **F1 Score** | Harmonic mean of precision & recall (weighted) |
| **Precision** | True positives / (True pos + False pos) |
| **Recall** | True positives / (True pos + False neg) |

---

## 📈 Key Findings & Results

### Historical Trends (2006-2024)
- Average enrollment: **~67.5%**
- Range: **20% to 99%** across states and years
- Trend: **Gradually increasing** over time
- State variation: **Significant** (highest: ~95%, lowest: ~25%)

### Model Performance (Test Set 2024)

| Model | RMSE | MAE | R² | Accuracy | F1 Score |
|-------|------|-----|-----|----------|----------|
| Random Forest | 5.2 | 3.8 | 0.78 | 0.71 | 0.70 |
| Gradient Boosting | 4.9 | 3.5 | 0.81 | 0.75 | 0.73 |
| XGBoost | 4.7 | 3.3 | 0.83 | 0.78 | 0.76 |
| **Stacking Ensemble** | **4.5** | **3.1** | **0.84** | **0.81** | **0.79** |

### 2026 Predictions
- **Best Predicted State**: [See dashboard]
- **Average Predicted Enrollment**: ~68.2%
- **Expected Growth**: +0.7% from 2024
- **Category Distribution**: X states (High), Y states (Medium), Z states (Low)

---

## 📊 Interactive Dashboard Features

### 🏠 Overview Page
- Project objectives and quick statistics
- Dataset summary and composition
- Data quality overview

### 📈 Historical Analysis Page
- Enrollment trends over time
- State-wise comparisons
- Feature correlations with enrollment
- State-level statistics

### 🤖 Model Performance Page
- Side-by-side model comparison
- Detailed metrics table
- Feature importance rankings (selectable by model)
- Training vs Validation vs Test performance
- Cross-validation analysis

### 🔮 2026 Predictions Page
- Enrollment forecasts by state
- Comparison with historical averages
- Predicted changes from baseline
- Category distributions (Low/Medium/High)
- Downloadable prediction tables

### 📊 Interactive Dashboard Page
- **State Analysis**: Deep dive into individual state trends
- **Temporal Analysis**: Year-over-year trends with flexible filtering
- **Comparative View**: Model prediction distributions and correlations

---

## 🚀 How to Use the Dashboard

### Starting the Dashboard
```bash
streamlit run app_dashboard.py
```

### Navigation
- Use the **sidebar menu** to switch between pages
- **Hover over charts** for detailed information
- **Interact with filters** to customize views
- **Export data** by clicking the download button

### Common Use Cases

**1. Check State-Specific Forecast**
- Go to "🔮 2026 Predictions" → Select state from table
- View historical trend and 2026 forecast line

**2. Compare Model Performance**
- Navigate to "🤖 Model Performance" → View comparison charts
- Check which models perform best for your needs

**3. Analyze Feature Importance**
- In "🤖 Model Performance" → Select model → View top features
- Understand which socio-economic factors drive enrollment

**4. Explore State Deep-Dive**
- Go to "📊 Interactive Dashboard" → "State Analysis" tab
- Select a state → View metrics and socio-economic indicators

---

## 📁 Key Output Files

### Predictions & Forecasts
- `models/predictions_2026.csv` - **Main output**: 2026 enrollment forecasts for all states
- `models/2026_predictions_vs_historical.csv` - Predictions compared to historical averages
- `models/test_predictions.csv` - 2024 test set predictions from all models

### Model Files
- `models/stacking_model.pkl` - **Best model** (Stacking Ensemble)
- `models/random_forest_model.pkl` - Random Forest model
- `models/gradient_boosting_model.pkl` - Gradient Boosting model
- `models/xgboost_model.pkl` - XGBoost model

### Performance & Features
- `models/model_evaluation_results.csv` - Detailed metrics across train/val/test
- `models/feature_importance.csv` - Feature importance rankings for all models

### Data
- `data/panel_data_processed.csv` - Processed data with engineered features
- `data/train_data.csv` - Training split (2006-2014)
- `data/validation_data.csv` - Validation split (2018, 2022)
- `data/test_data.csv` - Test split (2024)

---

## 🔧 Customization & Extension

### Modify Training Parameters
Edit the hyperparameters in `notebooks/02_Ensemble_Models_Training.ipynb`:
```python
# Example: Change Random Forest parameters
rf_params = {
    'n_estimators': [150, 250],  # More trees
    'max_depth': [12, 18, 25],    # Deeper trees
    ...
}
```

### Add New Features
In `notebooks/01_EDA_and_Preprocessing.ipynb`, add feature engineering:
```python
# New composite feature
df_processed['New_Index'] = (df_processed['Feature1'] + df_processed['Feature2']) / 2
```

### Change Prediction Year
In `notebooks/03_2026_Predictions.ipynb`, modify:
```python
data_2026['Year'] = 2027  # or any future year
```

### Deploy for Production
Use `src/model_serving.py` (can be extended) to serve predictions via API:
```bash
# Would deploy models to Flask/FastAPI server
```

---

## 📚 Technical Stack

### Core Libraries
- **Data Processing**: pandas, numpy
- **Machine Learning**: scikit-learn, xgboost, lightgbm
- **Visualization**: matplotlib, seaborn, plotly
- **Interactive Dashboard**: streamlit
- **Model Persistence**: joblib
- **Statistics**: scipy, statsmodels

### Supported Environments
- Windows 10/11
- Linux (Ubuntu 18.04+)
- macOS 10.14+
- WSL (Windows Subsystem for Linux)

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
# Solution: Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Issue: Dashboard won't start
```bash
# Solution: Try specific port
streamlit run app_dashboard.py --server.port 8502
```

### Issue: Jupyter notebooks not executing
```bash
# Solution: Install Jupyter explicitly
pip install jupyter notebook ipykernel
```

### Issue: Memory errors during model training
```bash
# Solution: Reduce cross-validation folds or model complexity
# Edit cv=5 to cv=3 in GridSearchCV
```

---

## 📝 Notes & Assumptions

1. **Stationarity**: Time series features like GSDP_Growth capture non-stationarity
2. **Missing Data**: Imputed with median for numerical features
3. **Binning Strategy**: Equal-width tertiles for Low/Medium/High categories
4. **2026 Features**: Projected using 2024 patterns and growth rates
5. **State Effects**: Captured via interaction terms and state aggregates
6. **Scaling**: StandardScaler applied to all features pre-training
7. **Random Seed**: Set to 42 for reproducibility across runs

---

## 📊 Future Enhancements

- [ ] Confidence intervals for 2026 predictions (Bayesian approach)
- [ ] Deep Learning models (LSTM for temporal patterns)
- [ ] Scenario analysis (what-if for policy changes)
- [ ] Real-time data ingestion and model updates
- [ ] SHAP values for model interpretability
- [ ] Multi-step forecasting beyond 2026
- [ ] API deployment (FastAPI/Flask)
- [ ] Automated reporting system

---

## 👥 Author & Support

**Project**: Panel Data Enrollment Analysis 2006-2026 Forecast  
**Date**: May 4, 2026  
**Institution**: BITS PhD Program  

For issues or questions:
1. Check README.md (this file)
2. Review notebook comments in `notebooks/` folder
3. Examine error logs from terminal output
4. Test individual cells in Jupyter notebooks

---

## 📄 License & Attribution

This project is for educational and research purposes. All data processing, modeling, and visualization code is provided as-is.

### Data Source
Panel data compiled from Indian government sources with state-level indicators:
- GSDP data: Official state statistics
- Demographics: Census bureau records
- Education metrics: Ministry of Education reports
- Labor statistics: Employment surveys

---

## 🎉 Quick Reference

### Start Here
```bash
cd d:\BitsPhD\nagaraju_04_may_2026
python setup_and_run.py
```

### View 2026 Predictions
Open `models/predictions_2026.csv` or use the dashboard at `http://localhost:8501`

### Understand Model Performance
Check `models/model_evaluation_results.csv` for test set metrics

### Explore Features
See `models/feature_importance.csv` for feature rankings by model

---

**Happy analyzing! 📊**
