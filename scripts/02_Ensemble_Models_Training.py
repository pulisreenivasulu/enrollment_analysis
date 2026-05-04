#!/usr/bin/env python3
"""
Ensemble Models & Performance Evaluation
Random Forest, Gradient Boosting, XGBoost, and Stacking Regression with Hyperparameter Tuning
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')

from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, StackingRegressor
from sklearn.linear_model import Ridge
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score, accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import GridSearchCV
import joblib

# Set random seed for reproducibility
np.random.seed(42)

# Create directories
os.makedirs('../models', exist_ok=True)
os.makedirs('../visualizations', exist_ok=True)

print("\n" + "="*70)
print("ENSEMBLE MODELS & PERFORMANCE EVALUATION")
print("="*70)

print("\n" + "="*70)
print("STEP 1: LOAD DATA")
print("="*70)

# Load data splits
train_data = pd.read_csv('../data/train_data.csv')
val_data = pd.read_csv('../data/validation_data.csv')
test_data = pd.read_csv('../data/test_data.csv')

print(f"[OK] Train set: {train_data.shape}")
print(f"[OK] Validation set: {val_data.shape}")
print(f"[OK] Test set: {test_data.shape}")

print("\n" + "="*70)
print("STEP 2: PREPARE FEATURES & TARGET")
print("="*70)

# Define features and target
exclude_cols = ['State', 'Year', 'Enrolment_Pct', 'Enrolment_Category', 'State_Code']
feature_cols = [col for col in train_data.columns if col not in exclude_cols]

# Prepare X and y for each split
X_train = train_data[feature_cols]
y_train = train_data['Enrolment_Pct']

X_val = val_data[feature_cols]
y_val = val_data['Enrolment_Pct']

X_test = test_data[feature_cols]
y_test = test_data['Enrolment_Pct']

print(f"[OK] Feature count: {len(feature_cols)}")
print(f"[OK] X_train shape: {X_train.shape}")
print(f"[OK] X_val shape: {X_val.shape}")
print(f"[OK] X_test shape: {X_test.shape}")

print("\n" + "="*70)
print("STEP 3: FEATURE SCALING")
print("="*70)

# Feature scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# Convert back to DataFrames
X_train_scaled = pd.DataFrame(X_train_scaled, columns=feature_cols)
X_val_scaled = pd.DataFrame(X_val_scaled, columns=feature_cols)
X_test_scaled = pd.DataFrame(X_test_scaled, columns=feature_cols)

print("[OK] Features scaled successfully.")

print("\n" + "="*70)
print("STEP 4: BINNED METRICS FUNCTION")
print("="*70)

def compute_binned_metrics(y_actual, y_pred, bins=[0, 33.33, 66.67, 100]):
    """Compute Accuracy and F1 Score for regression predictions by binning."""
    y_actual_binned = pd.cut(y_actual, bins=bins, labels=['Low', 'Medium', 'High'])
    y_pred_binned = pd.cut(y_pred, bins=bins, labels=['Low', 'Medium', 'High'])
    
    # Convert to numeric labels
    y_actual_num = pd.factorize(y_actual_binned)[0]
    y_pred_num = pd.factorize(y_pred_binned)[0]
    
    accuracy = accuracy_score(y_actual_num, y_pred_num)
    f1 = f1_score(y_actual_num, y_pred_num, average='weighted', zero_division=0)
    precision = precision_score(y_actual_num, y_pred_num, average='weighted', zero_division=0)
    recall = recall_score(y_actual_num, y_pred_num, average='weighted', zero_division=0)
    
    return accuracy, f1, precision, recall

# Get percentile-based bins from training data
bin_low = y_train.quantile(0.33)
bin_high = y_train.quantile(0.67)
BINS = [0, bin_low, bin_high, 100]

print(f"[OK] Bins for categorization: {[f'{b:.2f}' for b in BINS]}")

print("\n" + "="*70)
print("STEP 5: MODEL TRAINING & HYPERPARAMETER TUNING")
print("="*70)

print("\n--- Training Random Forest ---")
rf_params = {
    'n_estimators': [100, 200],
    'max_depth': [10, 15, 20],
    'min_samples_split': [5, 10],
    'min_samples_leaf': [2, 4]
}

rf_model = RandomForestRegressor(random_state=42, n_jobs=-1)
rf_grid = GridSearchCV(rf_model, rf_params, cv=5, scoring='r2', n_jobs=-1, verbose=0)
rf_grid.fit(X_train_scaled, y_train)

print(f"[OK] Best RF params: {rf_grid.best_params_}")
print(f"[OK] Best CV R2 Score: {rf_grid.best_score_:.4f}")

rf_model_best = rf_grid.best_estimator_
joblib.dump(rf_model_best, '../models/random_forest_model.pkl')
print("[OK] Random Forest model saved.")

print("\n--- Training Gradient Boosting ---")
gb_params = {
    'n_estimators': [100, 200],
    'learning_rate': [0.01, 0.05],
    'max_depth': [3, 5, 7],
    'min_samples_split': [5, 10]
}

gb_model = GradientBoostingRegressor(random_state=42)
gb_grid = GridSearchCV(gb_model, gb_params, cv=5, scoring='r2', n_jobs=-1, verbose=0)
gb_grid.fit(X_train_scaled, y_train)

print(f"[OK] Best GB params: {gb_grid.best_params_}")
print(f"[OK] Best CV R2 Score: {gb_grid.best_score_:.4f}")

gb_model_best = gb_grid.best_estimator_
joblib.dump(gb_model_best, '../models/gradient_boosting_model.pkl')
print("[OK] Gradient Boosting model saved.")

print("\n--- Training XGBoost ---")
xgb_params = {
    'n_estimators': [100, 200],
    'learning_rate': [0.01, 0.05],
    'max_depth': [3, 5, 7],
    'subsample': [0.8, 1.0]
}

xgb_model = XGBRegressor(random_state=42, n_jobs=-1, verbosity=0)
xgb_grid = GridSearchCV(xgb_model, xgb_params, cv=5, scoring='r2', n_jobs=-1, verbose=0)
xgb_grid.fit(X_train_scaled, y_train)

print(f"[OK] Best XGB params: {xgb_grid.best_params_}")
print(f"[OK] Best CV R2 Score: {xgb_grid.best_score_:.4f}")

xgb_model_best = xgb_grid.best_estimator_
joblib.dump(xgb_model_best, '../models/xgboost_model.pkl')
print("[OK] XGBoost model saved.")

print("\n--- Training Stacking Ensemble ---")

# Base learners
base_learners = [
    ('rf', rf_model_best),
    ('gb', gb_model_best),
    ('xgb', xgb_model_best),
    ('lgb', LGBMRegressor(n_estimators=100, max_depth=7, learning_rate=0.05, random_state=42, verbosity=-1))
]

# Meta learner
meta_learner = Ridge(alpha=1.0)

# Stacking regressor
stacking_model = StackingRegressor(
    estimators=base_learners,
    final_estimator=meta_learner,
    cv=5
)

stacking_model.fit(X_train_scaled, y_train)
joblib.dump(stacking_model, '../models/stacking_model.pkl')
print("[OK] Stacking model trained and saved.")

print("\n" + "="*70)
print("STEP 6: MODEL EVALUATION")
print("="*70)

def evaluate_model(model, X_train, y_train, X_val, y_val, X_test, y_test, model_name):
    """Evaluate model on train, validation, and test sets."""
    results = {'Model': model_name}
    
    # Predictions
    y_train_pred = model.predict(X_train)
    y_val_pred = model.predict(X_val)
    y_test_pred = model.predict(X_test)
    
    # Regression metrics
    for dataset_name, y_true, y_pred in [('Train', y_train, y_train_pred), 
                                          ('Val', y_val, y_val_pred), 
                                          ('Test', y_test, y_test_pred)]:
        rmse = np.sqrt(mean_squared_error(y_true, y_pred))
        mae = mean_absolute_error(y_true, y_pred)
        r2 = r2_score(y_true, y_pred)
        
        # Binned metrics
        accuracy, f1, precision, recall = compute_binned_metrics(y_true, y_pred, BINS)
        
        results[f'{dataset_name}_RMSE'] = rmse
        results[f'{dataset_name}_MAE'] = mae
        results[f'{dataset_name}_R2'] = r2
        results[f'{dataset_name}_Accuracy'] = accuracy
        results[f'{dataset_name}_F1'] = f1
        results[f'{dataset_name}_Precision'] = precision
        results[f'{dataset_name}_Recall'] = recall
    
    return results, y_train_pred, y_val_pred, y_test_pred

# Evaluate all models
all_results = []
predictions = {}

for model, name in [(rf_model_best, 'Random Forest'),
                     (gb_model_best, 'Gradient Boosting'),
                     (xgb_model_best, 'XGBoost'),
                     (stacking_model, 'Stacking Ensemble')]:
    print(f"\nEvaluating {name}...")
    results, y_train_pred, y_val_pred, y_test_pred = evaluate_model(
        model, X_train_scaled, y_train, X_val_scaled, y_val, X_test_scaled, y_test, name
    )
    all_results.append(results)
    predictions[name] = {'train': y_train_pred, 'val': y_val_pred, 'test': y_test_pred}
    print(f"[OK] {name} evaluated")

# Create results dataframe
results_df = pd.DataFrame(all_results)
print("\n[OK] Model Evaluation Results:")
print(results_df[['Model', 'Test_RMSE', 'Test_MAE', 'Test_R2', 'Test_F1']].round(4))

# Save results
results_df.to_csv('../models/model_evaluation_results.csv', index=False)
print("\n[OK] Results saved to model_evaluation_results.csv")

# Best model by F1 score on test set
best_model_idx = results_df['Test_F1'].idxmax()
best_model_name = results_df.loc[best_model_idx, 'Model']
print(f"\n[BEST] Best Model (by Test F1): {best_model_name}")

print("\n" + "="*70)
print("STEP 7: FEATURE IMPORTANCE ANALYSIS")
print("="*70)

# Feature importance
rf_importance = pd.DataFrame({
    'Feature': feature_cols,
    'Importance': rf_model_best.feature_importances_
}).sort_values('Importance', ascending=False)

gb_importance = pd.DataFrame({
    'Feature': feature_cols,
    'Importance': gb_model_best.feature_importances_
}).sort_values('Importance', ascending=False)

xgb_importance = pd.DataFrame({
    'Feature': feature_cols,
    'Importance': xgb_model_best.feature_importances_
}).sort_values('Importance', ascending=False)

# Create feature importance visualization
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

axes[0, 0].barh(rf_importance['Feature'][:15], rf_importance['Importance'][:15], color='steelblue')
axes[0, 0].set_xlabel('Importance')
axes[0, 0].set_title('Random Forest - Top 15 Features')
axes[0, 0].invert_yaxis()

axes[0, 1].barh(gb_importance['Feature'][:15], gb_importance['Importance'][:15], color='lightcoral')
axes[0, 1].set_xlabel('Importance')
axes[0, 1].set_title('Gradient Boosting - Top 15 Features')
axes[0, 1].invert_yaxis()

axes[1, 0].barh(xgb_importance['Feature'][:15], xgb_importance['Importance'][:15], color='mediumseagreen')
axes[1, 0].set_xlabel('Importance')
axes[1, 0].set_title('XGBoost - Top 15 Features')
axes[1, 0].invert_yaxis()

# Model performance comparison
models = results_df['Model']
test_r2 = results_df['Test_R2']
test_f1 = results_df['Test_F1']
test_rmse = results_df['Test_RMSE']

x = np.arange(len(models))
width = 0.25
axes[1, 1].bar(x - width, test_r2, width, label='R2 Score', color='steelblue')
axes[1, 1].bar(x, test_f1, width, label='F1 Score', color='lightcoral')
axes[1, 1].bar(x + width, test_rmse/10, width, label='RMSE/10', color='mediumseagreen')
axes[1, 1].set_xlabel('Model')
axes[1, 1].set_ylabel('Score / Metric')
axes[1, 1].set_title('Model Performance Comparison (Test Set)')
axes[1, 1].set_xticks(x)
axes[1, 1].set_xticklabels(models, rotation=45, ha='right')
axes[1, 1].legend()
axes[1, 1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('../visualizations/05_feature_importance_and_model_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: 05_feature_importance_and_model_comparison.png")

# Save feature importance
feature_importance_all = pd.concat([
    rf_importance.assign(Model='Random Forest'),
    gb_importance.assign(Model='Gradient Boosting'),
    xgb_importance.assign(Model='XGBoost')
])
feature_importance_all.to_csv('../models/feature_importance.csv', index=False)
print("[OK] Feature importance saved to feature_importance.csv")

print("\n" + "="*70)
print("STEP 8: PREDICTION ANALYSIS")
print("="*70)

# Create prediction comparison dataframe for test set
pred_comparison = pd.DataFrame({
    'Actual': y_test.values,
    'State': test_data['State'].values,
    'Year': test_data['Year'].values,
    'RF_Pred': predictions['Random Forest']['test'],
    'GB_Pred': predictions['Gradient Boosting']['test'],
    'XGB_Pred': predictions['XGBoost']['test'],
    'Stacking_Pred': predictions['Stacking Ensemble']['test']
})

# Calculate ensemble average
pred_comparison['Ensemble_Avg'] = pred_comparison[['RF_Pred', 'GB_Pred', 'XGB_Pred', 'Stacking_Pred']].mean(axis=1)

# Calculate errors
for col in ['RF_Pred', 'GB_Pred', 'XGB_Pred', 'Stacking_Pred', 'Ensemble_Avg']:
    pred_comparison[f'{col}_Error'] = abs(pred_comparison['Actual'] - pred_comparison[col])

print("\n[OK] Prediction Comparison (Test Set - First 10 rows):")
print(pred_comparison.head(10).round(2))

# Save predictions
pred_comparison.to_csv('../models/test_predictions.csv', index=False)
print("\n[OK] Test predictions saved to test_predictions.csv")

# Summary statistics
print("\n=== PREDICTION ERROR ANALYSIS ===")
error_summary = pd.DataFrame({
    'Model': ['Random Forest', 'Gradient Boosting', 'XGBoost', 'Stacking Ensemble', 'Ensemble Average'],
    'Mean_Error': [
        pred_comparison['RF_Pred_Error'].mean(),
        pred_comparison['GB_Pred_Error'].mean(),
        pred_comparison['XGB_Pred_Error'].mean(),
        pred_comparison['Stacking_Pred_Error'].mean(),
        pred_comparison['Ensemble_Avg_Error'].mean()
    ],
    'Max_Error': [
        pred_comparison['RF_Pred_Error'].max(),
        pred_comparison['GB_Pred_Error'].max(),
        pred_comparison['XGB_Pred_Error'].max(),
        pred_comparison['Stacking_Pred_Error'].max(),
        pred_comparison['Ensemble_Avg_Error'].max()
    ]
})

print(error_summary.round(4))

print("\n" + "="*70)
print("[OK] MODEL TRAINING COMPLETED SUCCESSFULLY!")
print("="*70 + "\n")
