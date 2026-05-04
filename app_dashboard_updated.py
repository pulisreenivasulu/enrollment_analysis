import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
from sklearn.preprocessing import StandardScaler
import warnings
import os
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Panel Data Enrollment Analysis & Prediction",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .header-title {
        font-size: 2.5em;
        color: #1f77b4;
        font-weight: bold;
        margin-bottom: 10px;
        text-align: center;
    }
    .section-header {
        font-size: 1.8em;
        color: #2ca02c;
        font-weight: bold;
        margin-top: 20px;
        margin-bottom: 10px;
        border-bottom: 3px solid #2ca02c;
        padding-bottom: 5px;
    }
    .insight-box {
        background-color: #f0f7ff;
        border-left: 4px solid #1f77b4;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .metric-box {
        background-color: #e8f5e9;
        border-left: 4px solid #2ca02c;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .warning-box {
        background-color: #fff3e0;
        border-left: 4px solid #ff9800;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .model-card {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Load data and models
@st.cache_resource
def load_data_and_models():
    import os
    
    # Load raw data
    try:
        df_raw = pd.read_csv('data/panel_data_clean.csv')
    except:
        df_raw = pd.read_csv('panel_data_clean.csv')
    
    # Initialize data dict
    data_dict = {
        'df_processed': df_raw,
        'predictions_2026': None,
        'model_results': None,
        'test_predictions': None,
        'feature_importance': None,
        'comparison_2026': None,
        'models': {}
    }
    
    # Try to load processed data and models if they exist
    if os.path.exists('data/panel_data_processed.csv'):
        try:
            data_dict['df_processed'] = pd.read_csv('data/panel_data_processed.csv')
        except:
            pass
    
    if os.path.exists('models/predictions_2026.csv'):
        try:
            data_dict['predictions_2026'] = pd.read_csv('models/predictions_2026.csv')
        except:
            pass
    
    if os.path.exists('models/model_evaluation_results.csv'):
        try:
            data_dict['model_results'] = pd.read_csv('models/model_evaluation_results.csv')
        except:
            pass
    
    if os.path.exists('models/test_predictions.csv'):
        try:
            data_dict['test_predictions'] = pd.read_csv('models/test_predictions.csv')
        except:
            pass
    
    if os.path.exists('models/feature_importance.csv'):
        try:
            data_dict['feature_importance'] = pd.read_csv('models/feature_importance.csv')
        except:
            pass
    
    if os.path.exists('models/2026_predictions_vs_historical.csv'):
        try:
            data_dict['comparison_2026'] = pd.read_csv('models/2026_predictions_vs_historical.csv')
        except:
            pass
    
    # Try to load models
    model_files = ['random_forest_model.pkl', 'gradient_boosting_model.pkl', 
                   'xgboost_model.pkl', 'stacking_model.pkl']
    model_names = ['Random Forest', 'Gradient Boosting', 'XGBoost', 'Stacking Ensemble']
    
    for model_file, model_name in zip(model_files, model_names):
        if os.path.exists(f'models/{model_file}'):
            try:
                data_dict['models'][model_name] = joblib.load(f'models/{model_file}')
            except:
                pass
    
    return data_dict

data_dict = load_data_and_models()
df = data_dict['df_processed']

# Sidebar navigation
st.sidebar.markdown("# 🎯 Main Navigation")
page = st.sidebar.radio("Select Page:", [
    "🏠 Home",
    "📊 Data Exploration & EDA",
    "🤖 Model Selection & Comparison",
    "🔮 Make Predictions"
])

# ==============================================
# PAGE 1: HOME
# ==============================================
if page == "🏠 Home":
    st.markdown("<div class='header-title'>📊 School Enrollment Analysis & Prediction System</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📚 Total Records", f"{len(df)}", "Observations")
    with col2:
        st.metric("🗺️ States Covered", f"{df['State'].nunique()}", "India")
    with col3:
        st.metric("📅 Years", f"{df['Year'].min()}-{df['Year'].max()}", "Time Period")
    with col4:
        st.metric("🎯 Features", len(df.columns), "Indicators")
    
    st.markdown("---")
    
    st.markdown("## 🎯 Project Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📋 What This Project Does
        
        1. **Analyzes Historical Data** (2006-2024)
           - Enrollment trends by state
           - Socio-economic indicators
           - Correlation analysis
        
        2. **Trains Ensemble Models**
           - Random Forest
           - Gradient Boosting
           - XGBoost
           - Stacking Ensemble
        
        3. **Evaluates Performance**
           - Test metrics (RMSE, MAE, R²)
           - Classification metrics (Accuracy, F1)
           - Feature importance ranking
        """)
    
    with col2:
        st.markdown("""
        ### 🚀 What You Can Do
        
        1. **Explore Data**
           - View distributions
           - Check correlations
           - Understand trends
        
        2. **Compare Models**
           - See performance metrics
           - Feature importance
           - Predictions comparison
        
        3. **Make Predictions**
           - Generate custom predictions
           - For any state
           - For any year
        """)
    
    st.markdown("---")
    
    st.markdown("## 📊 Key Statistics")
    
    stat_col1, stat_col2, stat_col3 = st.columns(3)
    
    with stat_col1:
        avg_enroll = df['Enrolment_Pct'].mean()
        st.markdown(f"""
        <div class='metric-box'>
        <strong>Average Enrollment</strong><br>
        <span style='font-size: 2em; color: #2ca02c;'>{avg_enroll:.2f}%</span><br>
        <small>Across all states and years</small>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col2:
        min_enroll = df['Enrolment_Pct'].min()
        max_enroll = df['Enrolment_Pct'].max()
        st.markdown(f"""
        <div class='metric-box'>
        <strong>Enrollment Range</strong><br>
        <span style='font-size: 1.5em; color: #2ca02c;'>{min_enroll:.1f}% - {max_enroll:.1f}%</span><br>
        <small>Minimum to Maximum</small>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col3:
        if data_dict['model_results'] is not None and len(data_dict['model_results']) > 0:
            best_model = data_dict['model_results'].loc[data_dict['model_results']['Test_F1'].idxmax(), 'Model']
            best_f1 = data_dict['model_results']['Test_F1'].max()
            st.markdown(f"""
            <div class='model-card'>
            <strong>Best Performing Model</strong><br>
            <span style='font-size: 1.5em; color: #9c27b0;'>{best_model}</span><br>
            <small>F1 Score: {best_f1:.4f}</small>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class='model-card'>
            <strong>Models Status</strong><br>
            <span style='font-size: 1.5em; color: #9c27b0;'>Pending</span><br>
            <small>Run notebooks to train models</small>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("## 📍 Next Steps")
    st.info("""
    **👉 Start Here:**
    1. Go to **"📊 Data Exploration & EDA"** to understand the data
    2. Visit **"🤖 Model Selection & Comparison"** to see model performance
    3. Use **"🔮 Make Predictions"** to generate custom predictions
    """)

# ==============================================
# PAGE 2: DATA EXPLORATION & EDA
# ==============================================
elif page == "📊 Data Exploration & EDA":
    st.markdown("<div class='section-header'>📊 Data Exploration & Analysis</div>", unsafe_allow_html=True)
    
    # EDA Tabs
    eda_tab1, eda_tab2, eda_tab3, eda_tab4, eda_tab5 = st.tabs(
        ["Overview", "Distributions", "Trends", "Correlations", "Insights"]
    )
    
    # TAB 1: Overview
    with eda_tab1:
        st.markdown("### 📋 Dataset Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📚 Total Records", len(df))
        with col2:
            st.metric("🗺️ States", df['State'].nunique())
        with col3:
            st.metric("📅 Years", f"{df['Year'].min()}-{df['Year'].max()}")
        with col4:
            st.metric("📊 Features", len(df.columns))
        
        st.markdown("### 🎯 Target Variable: Enrollment Percentage")
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("Mean", f"{df['Enrolment_Pct'].mean():.2f}%")
        with col2:
            st.metric("Median", f"{df['Enrolment_Pct'].median():.2f}%")
        with col3:
            st.metric("Std Dev", f"{df['Enrolment_Pct'].std():.2f}%")
        with col4:
            st.metric("Min", f"{df['Enrolment_Pct'].min():.2f}%")
        with col5:
            st.metric("Max", f"{df['Enrolment_Pct'].max():.2f}%")
        
        st.markdown("""
        <div class='insight-box'>
        <strong>📌 What This Means:</strong><br>
        The enrollment percentage varies significantly across states and years, ranging from 20% to 99%. 
        The average enrollment is around 67.5%, indicating room for improvement in many states.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📋 Sample Data")
        st.dataframe(df.head(10), width='stretch')
    
    # TAB 2: Distributions
    with eda_tab2:
        st.markdown("### 📊 Enrollment Distribution Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.histogram(
                df, x='Enrolment_Pct', nbins=30,
                title='Enrollment Percentage Distribution',
                labels={'Enrolment_Pct': 'Enrollment (%)'},
                color_discrete_sequence=['#1f77b4']
            )
            fig.add_vline(df['Enrolment_Pct'].mean(), line_dash="dash", line_color="red",
                         annotation_text=f"Mean: {df['Enrolment_Pct'].mean():.1f}%")
            st.plotly_chart(fig, width='stretch')
        
        with col2:
            fig = px.box(
                df, y='Enrolment_Pct',
                title='Enrollment Range & Outliers',
                labels={'Enrolment_Pct': 'Enrollment (%)'},
                color_discrete_sequence=['#2ca02c']
            )
            st.plotly_chart(fig, width='stretch')
        
        st.markdown("""
        <div class='insight-box'>
        <strong>🔍 What to Look For:</strong><br>
        • <strong>Left-skewed distribution:</strong> Most states have higher enrollment<br>
        • <strong>Outliers:</strong> Few states with very low enrollment (concerns)<br>
        • <strong>Central tendency:</strong> Most states cluster around 60-80% enrollment
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📈 Enrollment by Year")
        
        fig = px.box(
            df, x='Year', y='Enrolment_Pct',
            title='Enrollment Distribution by Year',
            labels={'Enrolment_Pct': 'Enrollment (%)'},
            color_discrete_sequence=['#ff7f0e']
        )
        st.plotly_chart(fig, width='stretch')
        
        st.markdown("""
        <div class='insight-box'>
        <strong>📌 Key Observation:</strong><br>
        Enrollment trends show gradual improvement over time, with increasing median and reduced variance.
        </div>
        """, unsafe_allow_html=True)
    
    # TAB 3: Trends
    with eda_tab3:
        st.markdown("### 📈 Enrollment Trends Over Time")
        
        yearly_avg = df.groupby('Year')['Enrolment_Pct'].agg(['mean', 'std', 'min', 'max']).reset_index()
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=yearly_avg['Year'], y=yearly_avg['mean'],
            mode='lines+markers', name='Average',
            line=dict(color='#1f77b4', width=3)
        ))
        
        fig.add_trace(go.Scatter(
            x=yearly_avg['Year'], y=yearly_avg['max'],
            fill=None, mode='lines', name='Max',
            line=dict(color='rgba(0,100,80,0)')
        ))
        
        fig.add_trace(go.Scatter(
            x=yearly_avg['Year'], y=yearly_avg['min'],
            fill='tonexty', mode='lines', name='Min',
            line=dict(color='rgba(0,100,80,0)'),
            fillcolor='rgba(0,100,80,0.2)'
        ))
        
        fig.update_layout(
            title='Enrollment Trends: Mean with Min-Max Range',
            xaxis_title='Year',
            yaxis_title='Enrollment (%)',
            hovermode='x unified',
            height=500
        )
        
        st.plotly_chart(fig, width='stretch')
        
        st.markdown("""
        <div class='insight-box'>
        <strong>📌 Trend Analysis:</strong><br>
        • <strong>Upward Trend:</strong> Enrollment increasing from 2006 to 2024<br>
        • <strong>Stability:</strong> Variance reducing over time (consistency improving)<br>
        • <strong>Growth Rate:</strong> Gradual but steady improvement
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📊 Top 10 States by Average Enrollment")
        
        state_avg = df.groupby('State')['Enrolment_Pct'].mean().sort_values(ascending=False).head(10)
        
        fig = px.bar(
            x=state_avg.values, y=state_avg.index,
            orientation='h', title='Top 10 States by Average Enrollment',
            labels={'x': 'Average Enrollment (%)', 'y': 'State'},
            color=state_avg.values,
            color_continuous_scale='Viridis'
        )
        
        st.plotly_chart(fig, width='stretch')
    
    # TAB 4: Correlations
    with eda_tab4:
        st.markdown("### 🔗 Feature Correlations with Enrollment")
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        exclude_cols = ['Year', 'Year_Idx', 'State_Code', 'State_Year_Interaction']
        numeric_cols = [col for col in numeric_cols if col not in exclude_cols and col != 'Enrolment_Pct']
        
        corr_with_target = df[numeric_cols + ['Enrolment_Pct']].corr()['Enrolment_Pct'].drop('Enrolment_Pct').sort_values()
        
        fig = px.bar(
            x=corr_with_target.values, y=corr_with_target.index,
            orientation='h', title="Feature Correlations with Enrollment",
            labels={'x': 'Correlation Coefficient', 'y': 'Feature'},
            color=corr_with_target.values,
            color_continuous_scale='RdBu',
            color_continuous_midpoint=0
        )
        
        st.plotly_chart(fig, width='stretch')
        
        st.markdown("""
        <div class='insight-box'>
        <strong>🔍 Correlation Insights:</strong><br>
        • <strong>Positive Correlations:</strong> Literacy, GSDP, Schools increase enrollment<br>
        • <strong>Negative Correlations:</strong> Poverty, unemployment decrease enrollment<br>
        • <strong>Strongest Factors:</strong> Look at top/bottom items
        </div>
        """, unsafe_allow_html=True)
    
    # TAB 5: Insights
    with eda_tab5:
        st.markdown("### 💡 Key Insights & Explanations")
        
        st.markdown("""
        #### 📊 What the Data is Telling Us
        
        **1. Enrollment Improvement**
        - School enrollment percentages are gradually increasing
        - This indicates improved access and participation in education
        - More children are getting enrolled in school
        
        **2. State Variations**
        - Significant differences between states
        - Some states have near-universal enrollment (>90%)
        - Others lag significantly (<40%)
        - Regional policies and resources play a major role
        
        **3. Socio-Economic Drivers**
        - **Literacy Rate**: Educated parents send children to school
        - **GSDP (Economic Growth)**: Wealthier states invest more in education
        - **Poverty Rate**: Poverty forces children to work instead of schooling
        - **School Infrastructure**: More schools = better access
        - **Teacher Ratios**: Good PTR (Primary Teacher Ratio) ensures quality
        
        **4. Temporal Patterns**
        - Year-to-year changes are gradual (not sudden)
        - Lagged effects: Previous year's enrollment affects current
        - Policy changes take time to show effects
        
        **5. Predictability**
        - These variables create predictable patterns
        - Machine learning can leverage these relationships
        - Similar states show similar enrollment patterns
        """)
        
        st.markdown("---")
        
        st.markdown("### 📈 Variable Explanations")
        
        var_explanations = {
            'Enrolment_Pct': 'Percentage of school-age children enrolled (Target Variable)',
            'Literacy_Rate': 'Percentage of literate population - Educated parents value education',
            'GSDP_Crore': 'Gross State Domestic Product - Economic capacity for education investment',
            'Population_Lakhs': 'Total population - Demographic size of state',
            'Poverty_Rate': 'Percentage below poverty line - Economic stress reduces enrollment',
            'Unemployment_Rate': 'Job availability - Economic opportunity affects schooling',
            'Schools_per_Lakh': 'School infrastructure - More schools = better access',
            'PTR_Primary': 'Primary Teacher Ratio - Affects education quality',
            'Rural_Pop_Pct': 'Rural population percentage - Rural areas have less access',
            'Child_Labour_Rate': 'Child labor percentage - Children working instead of schooling'
        }
        
        for var, explanation in var_explanations.items():
            st.markdown(f"""
            <div class='metric-box'>
            <strong>{var}</strong><br>
            {explanation}
            </div>
            """, unsafe_allow_html=True)

# ==============================================
# PAGE 3: MODEL SELECTION & COMPARISON
# ==============================================
elif page == "🤖 Model Selection & Comparison":
    st.markdown("<div class='section-header'>🤖 Model Performance & Comparison</div>", unsafe_allow_html=True)
    
    if data_dict['model_results'] is None:
        st.warning("""
        ⚠️ **Model Results Not Available Yet**
        
        To generate model results and predictions:
        1. Go to the `notebooks/` folder
        2. Run `01_EDA_and_Preprocessing.ipynb` first
        3. Then run `02_Ensemble_Models_Training.ipynb`
        4. Finally run `03_2026_Predictions.ipynb`
        
        This will generate all the required model files and predictions.
        
        **Quick Start:** Run setup_and_run.py to automatically execute all notebooks.
        """)
        st.stop()
    
    model_results = data_dict['model_results']
    
    st.markdown("### 📊 All Models Performance (Test Set)")
    
    # Display metrics table
    display_cols = ['Model', 'Test_RMSE', 'Test_MAE', 'Test_R2', 'Test_Accuracy', 'Test_F1']
    results_display = model_results[display_cols].copy()
    results_display.columns = ['Model', 'RMSE (Lower Better)', 'MAE (Lower Better)', 'R² (Higher Better)', 'Accuracy (Higher Better)', 'F1 Score (Higher Better)']
    
    st.dataframe(results_display.round(4), width='stretch')
    
    st.markdown("""
    <div class='insight-box'>
    <strong>📌 How to Read These Metrics:</strong><br>
    • <strong>RMSE/MAE:</strong> Average prediction error in percentage points (lower is better)<br>
    • <strong>R² Score:</strong> Proportion of variance explained (higher = 0-1, higher is better)<br>
    • <strong>Accuracy:</strong> Percentage of correct category predictions (higher is better)<br>
    • <strong>F1 Score:</strong> Balance between precision and recall (higher is better)
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Model Selection
    st.markdown("### 🎯 Compare Individual Models")
    
    selected_model = st.selectbox(
        "Select a model to explore:",
        model_results['Model'].unique(),
        key='model_selector'
    )
    
    model_data = model_results[model_results['Model'] == selected_model].iloc[0]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class='model-card'>
        <strong>{selected_model}</strong><br>
        <strong>Test R² Score:</strong> {model_data['Test_R2']:.4f}<br>
        <strong>Test F1 Score:</strong> {model_data['Test_F1']:.4f}<br>
        <strong>Test RMSE:</strong> {model_data['Test_RMSE']:.4f}%<br>
        <strong>Test MAE:</strong> {model_data['Test_MAE']:.4f}%
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='model-card'>
        <strong>Accuracy & Precision</strong><br>
        <strong>Accuracy:</strong> {model_data['Test_Accuracy']:.4f}<br>
        <strong>Precision:</strong> {model_data['Test_Precision']:.4f}<br>
        <strong>Recall:</strong> {model_data['Test_Recall']:.4f}<br>
        <strong>Train R²:</strong> {model_data['Train_R2']:.4f}
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class='model-card'>
        <strong>Model Reliability</strong><br>
        <strong>Val R²:</strong> {model_data['Val_R2']:.4f}<br>
        <strong>Val F1:</strong> {model_data['Val_F1']:.4f}<br>
        <strong>Overfitting Gap:</strong> {abs(model_data['Train_R2'] - model_data['Test_R2']):.4f}<br>
        <small>(Lower = More Stable)</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Feature importance for selected model
    st.markdown(f"### 📊 Feature Importance - {selected_model}")
    
    feature_imp = data_dict['feature_importance'][
        data_dict['feature_importance']['Model'] == selected_model
    ].nlargest(15, 'Importance')
    
    fig = px.bar(
        feature_imp, x='Importance', y='Feature',
        title=f"Top 15 Features - {selected_model}",
        color='Importance',
        color_continuous_scale='Viridis',
        orientation='h'
    )
    
    st.plotly_chart(fig, width='stretch')
    
    st.markdown("""
    <div class='insight-box'>
    <strong>📌 Feature Importance Explanation:</strong><br>
    Shows which features the model considers most important for prediction. 
    Higher values mean the model relies more on that feature.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Model Comparison Chart
    st.markdown("### 📊 Performance Comparison: All Models")
    
    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=("R² Score", "F1 Score", "RMSE"),
        specs=[[{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}]]
    )
    
    fig.add_trace(
        go.Bar(x=model_results['Model'], y=model_results['Test_R2'], 
               name='R² Score', marker_color='#1f77b4'),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=model_results['Model'], y=model_results['Test_F1'], 
               name='F1 Score', marker_color='#2ca02c'),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Bar(x=model_results['Model'], y=model_results['Test_RMSE'], 
               name='RMSE', marker_color='#d62728'),
        row=1, col=3
    )
    
    fig.update_yaxes(title_text="Score", row=1, col=1)
    fig.update_yaxes(title_text="Score", row=1, col=2)
    fig.update_yaxes(title_text="Error (%)", row=1, col=3)
    
    fig.update_layout(height=400, showlegend=False, title_text="Test Set Metrics Comparison")
    
    st.plotly_chart(fig, width='stretch')
    
    st.markdown("---")
    
    # Model Selection with Session State
    st.markdown("### 🏆 Select Final Model for Predictions")
    
    best_r2_idx = model_results['Test_R2'].idxmax()
    best_f1_idx = model_results['Test_F1'].idxmax()
    best_rmse_idx = model_results['Test_RMSE'].idxmin()
    
    best_r2_model = model_results.loc[best_r2_idx, 'Model']
    best_f1_model = model_results.loc[best_f1_idx, 'Model']
    best_rmse_model = model_results.loc[best_rmse_idx, 'Model']
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info(f"""
        **Best R² Score:**\n
        {best_r2_model}\n
        Score: {model_results.loc[best_r2_idx, 'Test_R2']:.4f}
        """)
    
    with col2:
        st.success(f"""
        **Best F1 Score:**\n
        {best_f1_model}\n
        Score: {model_results.loc[best_f1_idx, 'Test_F1']:.4f}
        """)
    
    with col3:
        st.warning(f"""
        **Best RMSE (Lowest Error):**\n
        {best_rmse_model}\n
        Error: {model_results.loc[best_rmse_idx, 'Test_RMSE']:.4f}%
        """)
    
    st.markdown("---")
    
    final_model = st.selectbox(
        "🎯 Choose Final Model for Predictions:",
        model_results['Model'].unique(),
        index=list(model_results['Model'].unique()).index(best_f1_model),
        help="This model will be used in the Make Predictions tab"
    )
    
    st.success(f"✅ Final Model Selected: **{final_model}**")
    
    # Save to session state
    st.session_state.final_model = final_model

# ==============================================
# PAGE 4: MAKE PREDICTIONS
# ==============================================
elif page == "🔮 Make Predictions":
    st.markdown("<div class='section-header'>🔮 Generate Custom Predictions</div>", unsafe_allow_html=True)
    
    if not data_dict['models'] or len(data_dict['models']) == 0:
        st.warning("""
        ⚠️ **Models Not Trained Yet**
        
        To train models and enable predictions:
        1. Run the notebooks in the `notebooks/` folder:
           - `01_EDA_and_Preprocessing.ipynb`
           - `02_Ensemble_Models_Training.ipynb`
        
        2. Or run `setup_and_run.py` to execute everything automatically
        
        Once trained, you'll be able to make custom predictions here.
        """)
        st.stop()
    
    st.markdown("""
    ### 📋 How to Use This Section
    1. **Select a Model** from the dropdown
    2. **Choose a State** you want to predict for
    3. **Select a Year** for prediction
    4. **Adjust Parameters** (optional - uses latest data by default)
    5. **Generate** the prediction
    """)
    
    st.markdown("---")
    
    # Model Selection
    col1, col2 = st.columns(2)
    
    with col1:
        selected_pred_model = st.selectbox(
            "Select Model for Prediction:",
            ['Random Forest', 'Gradient Boosting', 'XGBoost', 'Stacking Ensemble'],
            key='pred_model_select'
        )
    
    with col2:
        prediction_year = st.number_input(
            "Select Year:",
            min_value=2006, max_value=2035, value=2026, step=1
        )
    
    # State Selection
    selected_state_pred = st.selectbox(
        "Select State:",
        sorted(df['State'].unique()),
        key='state_pred_select'
    )
    
    st.markdown("---")
    
    # Parameter Adjustment
    st.markdown("### ⚙️ Parameter Adjustment (Optional)")
    
    with st.expander("Click to adjust parameters", expanded=False):
        # Get latest state data
        latest_state_data = df[df['State'] == selected_state_pred].sort_values('Year').iloc[-1]
        
        # Add bounds checking to ensure values are within valid ranges
        literacy_val = max(30.0, min(99.0, float(latest_state_data.get('Literacy_Rate', 50.0) or 50.0)))
        gsdp_val = max(5000, min(5000000, int(latest_state_data.get('GSDP_Crore', 50000) or 50000)))
        poverty_val = max(0.0, min(50.0, float(latest_state_data.get('Poverty_Rate', 25.0) or 25.0)))
        unemployment_val = max(0.0, min(20.0, float(latest_state_data.get('Unemployment_Rate', 5.0) or 5.0)))
        schools_val = max(5, min(50, int(latest_state_data.get('Schools_per_Lakh', 20) or 20)))
        ptr_val = max(10.0, min(100.0, float(latest_state_data.get('PTR_Primary', 40.0) or 40.0)))
        population_val = max(10, min(5000, int(latest_state_data.get('Population_Lakhs', 500) or 500)))
        rural_val = max(5.0, min(95.0, float(latest_state_data.get('Rural_Pop_Pct', 50.0) or 50.0)))
        child_labour_val = max(0.0, min(10.0, float(latest_state_data.get('Child_Labour_Rate', 2.0) or 2.0)))
        
        param_col1, param_col2, param_col3 = st.columns(3)
        
        with param_col1:
            literacy = st.slider(
                "Literacy Rate (%):",
                min_value=30.0, max_value=99.0,
                value=literacy_val,
                step=0.1
            )
            gsdp = st.number_input(
                "GSDP (₹ Crores):",
                min_value=5000, max_value=5000000,
                value=gsdp_val,
                step=1000
            )
            poverty = st.slider(
                "Poverty Rate (%):",
                min_value=0.0, max_value=50.0,
                value=poverty_val,
                step=0.1
            )
        
        with param_col2:
            unemployment = st.slider(
                "Unemployment Rate (%):",
                min_value=0.0, max_value=20.0,
                value=unemployment_val,
                step=0.1
            )
            schools = st.slider(
                "Schools per Lakh Population:",
                min_value=5, max_value=50,
                value=schools_val,
                step=1
            )
            ptr = st.slider(
                "Primary Teacher Ratio:",
                min_value=10.0, max_value=100.0,
                value=ptr_val,
                step=0.5
            )
        
        with param_col3:
            population = st.number_input(
                "Population (Lakhs):",
                min_value=10, max_value=5000,
                value=population_val,
                step=10
            )
            rural_pct = st.slider(
                "Rural Population (%):",
                min_value=5.0, max_value=95.0,
                value=rural_val,
                step=0.1
            )
            child_labour = st.slider(
                "Child Labour Rate (%):",
                min_value=0.0, max_value=10.0,
                value=child_labour_val,
                step=0.1
            )
        
        st.info("💡 Tip: Leave default values to use latest state data")
    
    # Generate Prediction Button
    st.markdown("---")
    
    if st.button("🔮 Generate Prediction", width='stretch'):
        # Prepare prediction data
        pred_data = {
            'State': selected_state_pred,
            'Year': prediction_year,
            'GSDP_Crore': gsdp,
            'Population_Lakhs': population,
            'Rural_Pop_Pct': rural_pct,
            'PTR_Primary': ptr,
            'Poverty_Rate': poverty,
            'Literacy_Rate': literacy,
            'Unemployment_Rate': unemployment,
            'Child_Labour_Rate': child_labour,
            'Schools_per_Lakh': schools,
        }
        
        # Create feature vector
        state_code = {state: idx for idx, state in enumerate(df['State'].unique())}[selected_state_pred]
        
        features_dict = {
            'GSDP_Crore': gsdp,
            'Population_Lakhs': population,
            'Rural_Pop_Pct': rural_pct,
            'PTR_Primary': ptr,
            'Poverty_Rate': poverty,
            'Literacy_Rate': literacy,
            'Unemployment_Rate': unemployment,
            'Child_Labour_Rate': child_labour,
            'Schools_per_Lakh': schools,
            'Year_Idx': prediction_year - 2006,
            'GSDP_Log': np.log(gsdp) if gsdp > 0 else 0,
            'GSDP_Growth': 0.02,  # Average growth
            'Enrolment_Lag1': latest_state_data['Enrolment_Pct'],
            'Enrolment_Roll2': latest_state_data['Enrolment_Pct'],
            'Schools_Growth': 0.01,
            'Unemp_Lag1': latest_state_data['Unemployment_Rate'],
            'Poverty_Literacy_Ratio': poverty / literacy if literacy > 0 else 0,
            'Development_Index': (literacy + (100 - poverty)) / 2 / 100,
            'State_Code': state_code,
            'State_Year_Interaction': state_code * prediction_year,
            'Years_Since_2006': prediction_year - 2006,
            'Years_Squared': (prediction_year - 2006) ** 2,
            'State_Avg_Literacy': df[df['State'] == selected_state_pred]['Literacy_Rate'].mean(),
            'State_Avg_Poverty': df[df['State'] == selected_state_pred]['Poverty_Rate'].mean(),
            'State_Avg_GSDP': df[df['State'] == selected_state_pred]['GSDP_Crore'].mean(),
        }
        
        # Get feature columns in correct order
        exclude_cols = ['State', 'Year', 'Enrolment_Pct', 'Enrolment_Category', 'State_Code']
        feature_cols = [col for col in df.columns if col not in exclude_cols]
        
        # Create feature array
        X_pred = np.array([features_dict.get(col, 0) for col in feature_cols]).reshape(1, -1)
        
        # Scale features
        X_all = df[[col for col in feature_cols if col in df.columns]]
        scaler = StandardScaler()
        scaler.fit(X_all)
        X_pred_scaled = scaler.transform(X_pred)
        
        # Get model and make prediction
        model = data_dict['models'][selected_pred_model]
        prediction = model.predict(X_pred_scaled)[0]
        
        # Display results
        st.markdown("---")
        st.markdown("### 🎯 Prediction Results")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class='model-card'>
            <strong>State:</strong> {selected_state_pred}<br>
            <strong>Year:</strong> {prediction_year}<br>
            <strong>Model:</strong> {selected_pred_model}
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # Determine if prediction is High/Medium/Low
            bin_low = df['Enrolment_Pct'].quantile(0.33)
            bin_high = df['Enrolment_Pct'].quantile(0.67)
            
            if prediction < bin_low:
                category = "Red - Low"
                color = "#d62728"
            elif prediction < bin_high:
                category = "Yellow - Medium"
                color = "#ff7f0e"
            else:
                category = "Green - High"
                color = "#2ca02c"
            
            st.markdown(f"""
            <div style='background-color: {color}20; border-left: 4px solid {color}; padding: 15px; border-radius: 5px;'>
            <strong>Predicted Enrollment:</strong><br>
            <span style='font-size: 2.5em; color: {color};'>{prediction:.2f}%</span><br>
            <strong>Category:</strong> {category}
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            # Compare with historical
            hist_avg = df[df['State'] == selected_state_pred]['Enrolment_Pct'].mean()
            change = prediction - hist_avg
            change_pct = (change / hist_avg * 100) if hist_avg > 0 else 0
            
            st.markdown(f"""
            <div class='metric-box'>
            <strong>Historical Average:</strong> {hist_avg:.2f}%<br>
            <strong>Predicted Change:</strong> {change:+.2f}%<br>
            <strong>Percentage Change:</strong> {change_pct:+.1f}%<br>
            <small>{'Improvement' if change > 0 else 'Decline' if change < 0 else 'No Change'}</small>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 📊 Input Parameters Used")
        
        param_display = pd.DataFrame([
            ['Literacy Rate', f"{literacy:.1f}%"],
            ['GSDP', f"₹{gsdp:,} Crores"],
            ['Poverty Rate', f"{poverty:.1f}%"],
            ['Unemployment Rate', f"{unemployment:.1f}%"],
            ['Schools per Lakh', f"{schools}"],
            ['Primary Teacher Ratio', f"{ptr:.1f}"],
            ['Population', f"{population} Lakhs"],
            ['Rural Population', f"{rural_pct:.1f}%"],
            ['Child Labour Rate', f"{child_labour:.1f}%"],
        ], columns=['Parameter', 'Value'])
        
        st.dataframe(param_display, width='stretch')

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888; font-size: 0.9em;'>
    <p><strong>Panel Data Enrollment Analysis System</strong> | Prediction & Analysis Platform</p>
    <p>Built with Streamlit | Powered by Ensemble Machine Learning</p>
    <p>Data: 2006-2024 | Models: RF | GB | XGB | Stacking</p>
</div>
""", unsafe_allow_html=True)
