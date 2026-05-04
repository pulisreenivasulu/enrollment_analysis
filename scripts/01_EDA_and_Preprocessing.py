#!/usr/bin/env python3
"""
Panel Data Enrollment Analysis: EDA & Preprocessing
Objective: Predict 2026 enrollment percentages using historical panel data (2006-2024)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import warnings
import os

warnings.filterwarnings('ignore')

# Create directories if they don't exist
os.makedirs('../data', exist_ok=True)
os.makedirs('../visualizations', exist_ok=True)

print("\n" + "="*70)
print("STEP 1: LOAD AND EXPLORE DATA")
print("="*70)

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette('husl')

# Load data
df = pd.read_csv('../data/panel_data_clean.csv')
print(f"[OK] Data shape: {df.shape}")
print(f"\nFirst few rows:")
print(df.head())
print(f"\nData types:")
print(df.dtypes)
print(f"\nMissing values:")
print(df.isnull().sum())

# Basic statistics
print("\n" + "-"*70)
print("Target Variable (Enrolment_Pct) Statistics:")
print(df['Enrolment_Pct'].describe())
print(f"\nUnique States: {df['State'].nunique()}")
print(f"Unique Years: {sorted(df['Year'].unique())}")
print(f"\nData Range:")
print(f"  Years: {df['Year'].min()} to {df['Year'].max()}")
print(f"  Enrollment: {df['Enrolment_Pct'].min():.2f}% to {df['Enrolment_Pct'].max():.2f}%")

print("\n" + "="*70)
print("STEP 2: EXPLORATORY DATA ANALYSIS (EDA) WITH VISUALIZATIONS")
print("="*70)

# Distribution of enrollment percentage
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram
axes[0].hist(df['Enrolment_Pct'], bins=30, color='steelblue', edgecolor='black', alpha=0.7)
axes[0].set_xlabel('Enrollment Percentage (%)')
axes[0].set_ylabel('Frequency')
axes[0].set_title('Distribution of Enrollment Percentage')
axes[0].axvline(df['Enrolment_Pct'].mean(), color='red', linestyle='--', label=f'Mean: {df["Enrolment_Pct"].mean():.2f}%')
axes[0].axvline(df['Enrolment_Pct'].median(), color='orange', linestyle='--', label=f'Median: {df["Enrolment_Pct"].median():.2f}%')
axes[0].legend()

# Box plot by year
year_order = sorted(df['Year'].unique())
sns.boxplot(data=df, x='Year', y='Enrolment_Pct', ax=axes[1], order=year_order, palette='Set2')
axes[1].set_xlabel('Year')
axes[1].set_ylabel('Enrollment Percentage (%)')
axes[1].set_title('Enrollment Percentage by Year')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('../visualizations/01_enrollment_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: 01_enrollment_distribution.png")

# Enrollment trends by state over time
fig = px.line(df, x='Year', y='Enrolment_Pct', color='State', 
              title='Enrollment Trends by State Over Time',
              labels={'Enrolment_Pct': 'Enrollment (%)', 'Year': 'Year'},
              height=600)
fig.update_layout(hovermode='x unified', template='plotly_white')
fig.write_html('../visualizations/01_enrollment_trends_interactive.html')
print("[OK] Saved: 01_enrollment_trends_interactive.html")

# Average enrollment by state (heatmap-style visualization)
state_year_pivot = df.pivot_table(values='Enrolment_Pct', index='State', columns='Year', aggfunc='mean')

fig, ax = plt.subplots(figsize=(14, 10))
sns.heatmap(state_year_pivot, annot=True, fmt='.1f', cmap='RdYlGn', ax=ax, cbar_kws={'label': 'Enrollment (%)'})
ax.set_title('Average Enrollment Percentage by State and Year', fontsize=14, fontweight='bold')
ax.set_xlabel('Year')
ax.set_ylabel('State')
plt.tight_layout()
plt.savefig('../visualizations/02_state_year_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: 02_state_year_heatmap.png")

# Correlation heatmap of features
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
numeric_cols = [col for col in numeric_cols if col not in ['Year_Idx']]

corr_matrix = df[numeric_cols].corr()

fig, ax = plt.subplots(figsize=(16, 12))
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0, ax=ax, 
            cbar_kws={'label': 'Correlation'}, square=True)
ax.set_title('Correlation Matrix of Features', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('../visualizations/03_correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: 03_correlation_heatmap.png")

# Top correlations with target variable
target_corr = df[numeric_cols].corr()['Enrolment_Pct'].sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 8))
target_corr[1:16].plot(kind='barh', ax=ax, color='steelblue')
ax.set_xlabel('Correlation with Enrollment (%)')
ax.set_title('Top Features Correlated with Enrollment Percentage', fontsize=12, fontweight='bold')
ax.axvline(0, color='black', linestyle='-', linewidth=0.5)
plt.tight_layout()
plt.savefig('../visualizations/04_top_correlations.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: 04_top_correlations.png")

print("\n" + "="*70)
print("STEP 3: FEATURE ENGINEERING & DATA PREPARATION")
print("="*70)

# Create a copy for processing
df_processed = df.copy()

# Binned Enrollment Categories (for F1 Score calculation)
enrollment_low = df['Enrolment_Pct'].quantile(0.33)
enrollment_high = df['Enrolment_Pct'].quantile(0.67)

print(f"Enrollment Bins:")
print(f"  Low: < {enrollment_low:.2f}%")
print(f"  Medium: {enrollment_low:.2f}% - {enrollment_high:.2f}%")
print(f"  High: > {enrollment_high:.2f}%")

df_processed['Enrolment_Category'] = pd.cut(df_processed['Enrolment_Pct'], 
                                              bins=[0, enrollment_low, enrollment_high, 100],
                                              labels=['Low', 'Medium', 'High'])

print(f"\nEnrollment Category Distribution:")
print(df_processed['Enrolment_Category'].value_counts())

# Handle missing values
print(f"\nHandling missing values...")
missing = df_processed.isnull().sum()
if missing.sum() > 0:
    print("Missing values per column:")
    print(missing[missing > 0])
else:
    print("No missing values found.")

numeric_features = df_processed.select_dtypes(include=[np.number]).columns
for col in numeric_features:
    if df_processed[col].isnull().sum() > 0:
        df_processed[col].fillna(df_processed[col].median(), inplace=True)

# Double check for any remaining NaNs
if df_processed.isnull().sum().sum() > 0:
    df_processed = df_processed.dropna()
    print("Dropped rows with remaining NaNs")

print(f"Missing values after imputation: {df_processed.isnull().sum().sum()}")

# Create interaction features
print(f"\nCreating interaction features...")
state_mapping = {state: idx for idx, state in enumerate(df_processed['State'].unique())}
df_processed['State_Code'] = df_processed['State'].map(state_mapping)

# Interaction term: State × Year
df_processed['State_Year_Interaction'] = df_processed['State_Code'] * df_processed['Year']

# Time trend features
df_processed['Years_Since_2006'] = df_processed['Year'] - 2006
df_processed['Years_Squared'] = df_processed['Years_Since_2006'] ** 2

# State-level features (mean by state)
state_features = df_processed.groupby('State')[['Literacy_Rate', 'Poverty_Rate', 'GSDP_Crore']].transform('mean')
state_features.columns = ['State_Avg_Literacy', 'State_Avg_Poverty', 'State_Avg_GSDP']
df_processed = pd.concat([df_processed, state_features], axis=1)

print("New features created:")
print(f"  - State_Code")
print(f"  - State_Year_Interaction")
print(f"  - Years_Since_2006")
print(f"  - Years_Squared")
print(f"  - State-level average features")
print(f"\n[OK] Processed data shape: {df_processed.shape}")

print("\n" + "="*70)
print("STEP 4: TRAIN/VALIDATION/TEST SPLIT")
print("="*70)

# Define data splits
train_years = list(range(2006, 2015))  # 2006-2014
validation_years = [2018, 2022]
test_year = 2024

# Split data
train_data = df_processed[df_processed['Year'].isin(train_years)].copy()
val_data = df_processed[df_processed['Year'].isin(validation_years)].copy()
test_data = df_processed[df_processed['Year'] == test_year].copy()

print(f"Train set size: {train_data.shape[0]} records ({train_data['Year'].min()}-{train_data['Year'].max()})")
print(f"Validation set size: {val_data.shape[0]} records (years: {sorted(val_data['Year'].unique())})")
print(f"Test set size: {test_data.shape[0]} records (year: {test_data['Year'].unique()[0]})")

# Save processed data for model training
df_processed.to_csv('../data/panel_data_processed.csv', index=False)
train_data.to_csv('../data/train_data.csv', index=False)
val_data.to_csv('../data/validation_data.csv', index=False)
test_data.to_csv('../data/test_data.csv', index=False)

print("\n[OK] Data splits saved:")
print("   - ../data/panel_data_processed.csv")
print("   - ../data/train_data.csv")
print("   - ../data/validation_data.csv")
print("   - ../data/test_data.csv")

print("\n" + "="*70)
print("STEP 5: FEATURE SELECTION SUMMARY")
print("="*70)

# Features for modeling
exclude_cols = ['State', 'Year', 'Enrolment_Pct', 'Enrolment_Category', 'State_Code']
feature_cols = [col for col in df_processed.columns if col not in exclude_cols]

print(f"\nTotal features for modeling: {len(feature_cols)}")
print(f"\nFeature list:")
for i, feat in enumerate(feature_cols, 1):
    print(f"  {i:2d}. {feat}")

print("\n" + "="*70)
print("[OK] EDA & PREPROCESSING COMPLETED SUCCESSFULLY!")
print("="*70 + "\n")
