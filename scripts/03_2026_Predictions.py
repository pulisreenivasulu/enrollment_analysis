#!/usr/bin/env python3
"""
2026 Enrollment Predictions & Analysis
Fit best model to all historical data and predict for 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
import warnings
import os

warnings.filterwarnings('ignore')

from sklearn.preprocessing import StandardScaler
import joblib

# Create directories
os.makedirs('../models', exist_ok=True)
os.makedirs('../visualizations', exist_ok=True)

print("\n" + "="*70)
print("2026 ENROLLMENT PREDICTIONS & ANALYSIS")
print("="*70)

print("\n" + "="*70)
print("STEP 1: LOAD TRAINED MODELS")
print("="*70)

# Load processed data
df_processed = pd.read_csv('../data/panel_data_processed.csv')
test_predictions = pd.read_csv('../models/test_predictions.csv')
model_results = pd.read_csv('../models/model_evaluation_results.csv')

print(f"[OK] Historical data shape: {df_processed.shape}")
print(f"[OK] Test predictions shape: {test_predictions.shape}")

# Load trained models
rf_model = joblib.load('../models/random_forest_model.pkl')
gb_model = joblib.load('../models/gradient_boosting_model.pkl')
xgb_model = joblib.load('../models/xgboost_model.pkl')
stacking_model = joblib.load('../models/stacking_model.pkl')

print(f"[OK] All trained models loaded")
best_model = model_results.loc[model_results['Test_F1'].idxmax(), 'Model']
print(f"[BEST] Best model by Test F1: {best_model}")

print("\n" + "="*70)
print("STEP 2: PREPARE 2026 DATA FOR PREDICTION")
print("="*70)

# Get unique states
unique_states = df_processed['State'].unique()
print(f"Number of states: {len(unique_states)}")

# Get 2024 data as baseline
data_2024 = df_processed[df_processed['Year'] == 2024].copy()
print(f"[OK] 2024 data shape: {data_2024.shape}")

# Create 2026 data structure
data_2026 = data_2024.copy()
data_2026['Year'] = 2026
data_2026['Years_Since_2006'] = 2026 - 2006
data_2026['Years_Squared'] = data_2026['Years_Since_2006'] ** 2
data_2026['State_Year_Interaction'] = data_2026['State_Code'] * 2026

print(f"[OK] 2026 data prepared with updated year-related features")

print("\n" + "="*70)
print("STEP 3: SCALE FEATURES FOR PREDICTION")
print("="*70)

# Define features
exclude_cols = ['State', 'Year', 'Enrolment_Pct', 'Enrolment_Category', 'State_Code']
feature_cols = [col for col in data_2026.columns if col not in exclude_cols]

X_2026 = data_2026[feature_cols]

# Scale features using same approach
X_all = df_processed[feature_cols]
scaler = StandardScaler()
scaler.fit(X_all)

X_2026_scaled = scaler.transform(X_2026)
X_2026_scaled = pd.DataFrame(X_2026_scaled, columns=feature_cols)

print(f"[OK] 2026 features prepared and scaled")
print(f"[OK] X_2026_scaled shape: {X_2026_scaled.shape}")

print("\n" + "="*70)
print("STEP 4: GENERATE 2026 PREDICTIONS")
print("="*70)

# Make predictions using all models
print("\nGenerating predictions from all models...")
pred_2026_rf = rf_model.predict(X_2026_scaled)
pred_2026_gb = gb_model.predict(X_2026_scaled)
pred_2026_xgb = xgb_model.predict(X_2026_scaled)
pred_2026_stacking = stacking_model.predict(X_2026_scaled)
print("[OK] Predictions generated")

# Create predictions dataframe
predictions_2026 = pd.DataFrame({
    'State': data_2026['State'].values,
    'Year': 2026,
    'RF_Prediction': pred_2026_rf,
    'GB_Prediction': pred_2026_gb,
    'XGB_Prediction': pred_2026_xgb,
    'Stacking_Prediction': pred_2026_stacking
})

# Ensemble average
predictions_2026['Ensemble_Average'] = predictions_2026[['RF_Prediction', 'GB_Prediction', 'XGB_Prediction', 'Stacking_Prediction']].mean(axis=1)

# Weighted ensemble by test F1 scores
weights = model_results[['Model', 'Test_F1']].set_index('Model')['Test_F1'].to_dict()
total_weight = sum(weights.values())
normalized_weights = {k: v/total_weight for k, v in weights.items()}

predictions_2026['Weighted_Ensemble'] = (
    predictions_2026['RF_Prediction'] * normalized_weights['Random Forest'] +
    predictions_2026['GB_Prediction'] * normalized_weights['Gradient Boosting'] +
    predictions_2026['XGB_Prediction'] * normalized_weights['XGBoost'] +
    predictions_2026['Stacking_Prediction'] * normalized_weights['Stacking Ensemble']
)

# Categorize predictions
bin_low = df_processed['Enrolment_Pct'].quantile(0.33)
bin_high = df_processed['Enrolment_Pct'].quantile(0.67)

predictions_2026['Category'] = pd.cut(predictions_2026['Weighted_Ensemble'],
                                       bins=[0, bin_low, bin_high, 100],
                                       labels=['Low', 'Medium', 'High'])

print(f"\n[OK] 2026 ENROLLMENT PREDICTIONS (First 10 states):")
print(predictions_2026.head(10).round(2))

# Save predictions
predictions_2026.to_csv('../models/predictions_2026.csv', index=False)
print(f"\n[OK] Predictions saved to predictions_2026.csv")

# Summary statistics
print("\n" + "="*70)
print("2026 PREDICTIONS SUMMARY")
print("="*70)
print(f"\nWeighted Ensemble Predictions:")
print(f"  Mean: {predictions_2026['Weighted_Ensemble'].mean():.2f}%")
print(f"  Min: {predictions_2026['Weighted_Ensemble'].min():.2f}% ({predictions_2026.loc[predictions_2026['Weighted_Ensemble'].idxmin(), 'State']})")
print(f"  Max: {predictions_2026['Weighted_Ensemble'].max():.2f}% ({predictions_2026.loc[predictions_2026['Weighted_Ensemble'].idxmax(), 'State']})")
print(f"  Std Dev: {predictions_2026['Weighted_Ensemble'].std():.2f}%")

print(f"\nPredicted Categories:")
print(predictions_2026['Category'].value_counts())

print("\n" + "="*70)
print("STEP 5: HISTORICAL COMPARISON")
print("="*70)

# Compare with historical averages
state_historical_avg = df_processed.groupby('State')['Enrolment_Pct'].agg(['mean', 'min', 'max', 'std'])

comparison_2026 = predictions_2026[['State', 'Weighted_Ensemble']].copy()
comparison_2026.columns = ['State', 'Predicted_2026']
comparison_2026 = comparison_2026.set_index('State').join(state_historical_avg)
comparison_2026['Change_from_Mean'] = comparison_2026['Predicted_2026'] - comparison_2026['mean']
comparison_2026['Pct_Change'] = (comparison_2026['Change_from_Mean'] / comparison_2026['mean']) * 100

comparison_2026 = comparison_2026.reset_index().sort_values('Predicted_2026', ascending=False)

print(f"\n[OK] 2026 Predictions vs Historical Averages (Top 10):")
print(comparison_2026.head(10).round(2))

# Save comparison
comparison_2026.to_csv('../models/2026_predictions_vs_historical.csv', index=False)
print(f"\n[OK] Comparison saved to 2026_predictions_vs_historical.csv")

print("\n" + "="*70)
print("STEP 6: VISUALIZATIONS")
print("="*70)

# Visualization 1: 2026 Predictions Bar Chart
print("\nGenerating visualization 1: 2026 Predictions Bar Chart...")
fig = px.bar(
    comparison_2026.sort_values('Predicted_2026', ascending=True),
    x='Predicted_2026',
    y='State',
    orientation='h',
    title='2026 Enrollment Percentage Predictions by State (Weighted Ensemble)',
    labels={'Predicted_2026': 'Predicted Enrollment (%)', 'State': 'State'},
    color='Predicted_2026',
    color_continuous_scale='RdYlGn',
    height=600
)

fig.update_layout(showlegend=False, template='plotly_white', hovermode='closest')
fig.write_html('../visualizations/06_2026_predictions_bar.html')
print("[OK] Saved: 06_2026_predictions_bar.html")

# Visualization 2: Historical Trends + 2026 Forecast
print("Generating visualization 2: Historical Trends + 2026 Forecast...")
top_states = comparison_2026.nlargest(10, 'Predicted_2026')['State'].values

historical_top = df_processed[df_processed['State'].isin(top_states)].copy()
pred_2026_top = predictions_2026[predictions_2026['State'].isin(top_states)][['State', 'Weighted_Ensemble']].copy()
pred_2026_top.columns = ['State', 'Enrolment_Pct']
pred_2026_top['Year'] = 2026

# Combine
combined = pd.concat([historical_top[['State', 'Year', 'Enrolment_Pct']], pred_2026_top], ignore_index=True)

fig = px.line(
    combined,
    x='Year',
    y='Enrolment_Pct',
    color='State',
    title='Top 10 States: Historical Enrollment Trends and 2026 Forecast',
    labels={'Enrolment_Pct': 'Enrollment (%)', 'Year': 'Year'},
    markers=True,
    height=600
)

fig.update_layout(hovermode='x unified', template='plotly_white')
fig.write_html('../visualizations/07_historical_and_2026_forecast.html')
print("[OK] Saved: 07_historical_and_2026_forecast.html")

# Visualization 3: Prediction Distribution
print("Generating visualization 3: Prediction Distribution...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram
axes[0].hist(predictions_2026['Weighted_Ensemble'], bins=15, color='steelblue', edgecolor='black', alpha=0.7)
axes[0].axvline(predictions_2026['Weighted_Ensemble'].mean(), color='red', linestyle='--', 
                 label=f'Mean: {predictions_2026["Weighted_Ensemble"].mean():.2f}%')
axes[0].set_xlabel('Predicted Enrollment (%)')
axes[0].set_ylabel('Number of States')
axes[0].set_title('Distribution of 2026 Enrollment Predictions')
axes[0].legend()

# Box plot
axes[1].boxplot([predictions_2026['RF_Prediction'], predictions_2026['GB_Prediction'],
                  predictions_2026['XGB_Prediction'], predictions_2026['Stacking_Prediction'],
                  predictions_2026['Weighted_Ensemble']], 
                labels=['RF', 'GB', 'XGB', 'Stacking', 'Weighted'])
axes[1].set_ylabel('Predicted Enrollment (%)')
axes[1].set_title('2026 Predictions: Model Comparison')
axes[1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('../visualizations/08_2026_predictions_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: 08_2026_predictions_distribution.png")

# Visualization 4: Change from Historical Mean
print("Generating visualization 4: Change from Historical Mean...")
change_df = comparison_2026.sort_values('Change_from_Mean')

colors = ['lightcoral' if x < 0 else 'lightgreen' for x in change_df['Change_from_Mean']]

fig = go.Figure()
fig.add_trace(go.Bar(
    x=change_df['Change_from_Mean'],
    y=change_df['State'],
    orientation='h',
    marker=dict(color=colors),
    text=change_df['Change_from_Mean'].round(2),
    textposition='auto'
))

fig.update_layout(
    title='2026 Predicted Change from Historical Mean Enrollment',
    xaxis_title='Change in Enrollment (%)',
    yaxis_title='State',
    height=600,
    template='plotly_white',
    hovermode='closest'
)

fig.write_html('../visualizations/09_2026_change_from_historical.html')
print("[OK] Saved: 09_2026_change_from_historical.html")

print("\n" + "="*70)
print("[OK] 2026 PREDICTIONS GENERATION COMPLETED SUCCESSFULLY!")
print("="*70 + "\n")
