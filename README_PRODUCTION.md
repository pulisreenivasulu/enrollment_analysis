# 📊 Panel Data Enrollment Analysis & Prediction System

## 🎯 Project Overview

A comprehensive machine learning application for analyzing and predicting school enrollment rates across Indian states using panel data (2006-2024) with ensemble machine learning models and interactive Streamlit dashboard.

**Current Status**: ✅ **Production Ready** | Accessible from external networks

---

## ✨ New Features (Latest Update)

### 1. **📥 Custom Data Input**
- Upload your own data in CSV format
- Sample template provided and downloadable
- Automatic format validation
- Data preview and statistical summary
- Seamless integration with prediction workflow

### 2. **🌐 Production Deployment Ready**
- Accessible from outside the local network
- Multiple deployment options (Docker, Cloud, VPS)
- Security hardening for production use
- Comprehensive deployment guides
- Health monitoring and logging

---

## 🚀 Quick Access

### Application is Running Now!

```
Local URL:    http://localhost:8501
Network URL:  http://192.168.0.165:8501
External URL: http://124.123.141.152:8501
```

### Getting Started (3 Steps)

1. **View Dashboard**: Open any URL above in your browser
2. **Upload Data** (Optional): Go to "📥 Input Custom Data" page
3. **Make Predictions**: Use "🔮 Make Predictions" page

---

## 📚 System Features

### 6 Interactive Dashboard Pages

| Page | Purpose | Key Features |
|------|---------|--------------|
| 🏠 Home | Project Overview | Key metrics, project summary, navigation |
| 📊 Data Exploration | EDA Analysis | 5 visualization tabs, trends, correlations |
| 🤖 Model Comparison | Model Selection | 4 ensemble models, feature importance |
| 🔮 Make Predictions | Individual Predictions | Parameter adjustment, real-time results |
| 📥 Input Custom Data | Data Upload | Template download, format validation *(NEW)* |
| 📈 2026 Forecasts | Bulk Predictions | Visualization, tables, CSV download |

### Machine Learning Models

**4 Ensemble Models Trained & Evaluated:**
- **Random Forest**: R² = 0.9654, F1 = 0.8242
- **Gradient Boosting**: R² = 0.9744, F1 = 0.8242
- **XGBoost**: R² = 0.9604, F1 = 0.8242
- **Stacking Ensemble**: R² = 0.9734, F1 = 0.8242

### Data Pipeline

```
Raw Data (336 records)
    ↓
Preprocessing (308 records after cleaning)
    ↓
Feature Engineering (24 engineered features)
    ↓
Train/Val/Test Split (252/56/28)
    ↓
Model Training & Evaluation
    ↓
2026 Predictions (28 states)
```

---

## 📋 How to Use Custom Data Input

### Step 1: Download Sample Template
1. Go to "📥 Input Custom Data" page
2. Click "📥 Download Sample Template"
3. Opens `sample_data_template.csv`

### Step 2: Prepare Your Data
Fill in data with exactly 12 columns:
```
State, Year, Literacy_Rate, GSDP_Crore, Poverty_Rate,
Unemployment_Rate, Schools_per_Lakh, PTR_Primary,
Population_Lakhs, Rural_Pop_Pct, Child_Labour_Rate, Enrollment_Rate
```

### Step 3: Upload File
1. Click "Choose a CSV file"
2. Select your prepared CSV
3. System validates automatically

### Step 4: Review Data
- See data preview table
- Check statistical summary
- Verify all values are in valid ranges

### Step 5: Make Predictions
- Go to "🔮 Make Predictions"
- Use your uploaded data
- Generate predictions

---

## 🌐 Production Deployment

### Quick Deployment (Choose One)

#### Option 1: Simple Python Script
```bash
python deploy_production.py --host 0.0.0.0 --port 8501
```

#### Option 2: Docker (Recommended)
```bash
docker-compose up --build
```

#### Option 3: Direct Streamlit
```bash
streamlit run app_dashboard.py --server.address 0.0.0.0 --server.port 8501
```

### Cloud Platforms Supported
- ☁️ AWS EC2
- ☁️ Heroku
- ☁️ Google Cloud Run
- ☁️ Azure App Service
- ☁️ Linux VPS/Dedicated

See `PRODUCTION_DEPLOYMENT_GUIDE.md` for detailed instructions.

---

## 📁 Project Structure

```
nagaraju_04_may_2026/
├── app_dashboard.py              # Main Streamlit application
├── deploy_production.py           # Production deployment script
├── Dockerfile                     # Docker containerization
├── docker-compose.yml             # Docker Compose orchestration
├── .streamlit/
│   └── config.toml               # Streamlit configuration
├── scripts/
│   ├── 01_EDA_and_Preprocessing.py
│   ├── 02_Ensemble_Models_Training.py
│   └── 03_2026_Predictions.py
├── data/
│   ├── panel_data_clean.csv
│   ├── panel_data_processed.csv
│   ├── train_data.csv
│   ├── validation_data.csv
│   └── test_data.csv
├── models/
│   ├── random_forest_model.pkl
│   ├── gradient_boosting_model.pkl
│   ├── xgboost_model.pkl
│   └── stacking_model.pkl
├── visualizations/
│   ├── 01_enrollment_distribution.png
│   ├── 02_state_year_heatmap.png
│   ├── 03_correlation_heatmap.png
│   ├── 04_top_correlations.png
│   ├── 05_feature_importance_and_model_comparison.png
│   ├── 06_2026_predictions_bar.html
│   ├── 07_historical_and_2026_forecast.html
│   ├── 08_2026_predictions_distribution.png
│   └── 09_2026_change_from_historical.html
├── PRODUCTION_DEPLOYMENT_GUIDE.md
├── FEATURES_AND_DEPLOYMENT_GUIDE.md
├── QUICK_START.md
└── requirements.txt
```

---

## 📦 Technology Stack

### Backend & Data Processing
- **Python 3.9+**
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Scikit-Learn**: Machine learning
- **XGBoost**: Gradient boosting
- **LightGBM**: Light gradient boosting

### Frontend & Visualization
- **Streamlit**: Interactive dashboard
- **Plotly**: Interactive charts
- **Matplotlib**: Static visualizations
- **Seaborn**: Statistical graphics

### Deployment & DevOps
- **Docker**: Containerization
- **Docker Compose**: Orchestration
- **Streamlit Server**: Application server

---

## 🔒 Security Features

✅ **Enabled in Production:**
- XSRF Protection
- CORS enabled for API access
- Maximum file upload: 5 MB
- Input validation & sanitization
- Error handling & logging
- Headless mode for server environments

---

## 📊 Data Specifications

### Input Data Format
- **Total Records**: 336 (raw), 308 (processed)
- **States**: 28 Indian states
- **Time Period**: 2006-2024 (19 years)
- **Original Features**: 21
- **Engineered Features**: 24 (after processing)

### Target Variable
- **Enrollment_Rate**: School enrollment rate (%)

### Key Indicators
- Literacy Rate
- GSDP (Gross State Domestic Product)
- Poverty Rate
- Unemployment Rate
- School Infrastructure (Schools per Lakh, Teacher Ratio)
- Demographics (Population, Rural %)
- Child Labour Rate

---

## 📖 Documentation Files

| File | Purpose |
|------|---------|
| `QUICK_START.md` | 🚀 Quick reference for data input and deployment |
| `PRODUCTION_DEPLOYMENT_GUIDE.md` | 📚 Comprehensive deployment instructions |
| `FEATURES_AND_DEPLOYMENT_GUIDE.md` | ✨ Detailed feature documentation |
| `README.md` | 📄 This file |

---

## 🎯 Use Cases

1. **Education Planning**: Predict enrollment trends
2. **Policy Analysis**: Understand socio-economic factors
3. **Budget Allocation**: Plan education resources
4. **Trend Analysis**: Identify state-wise patterns
5. **Comparative Studies**: Compare states and years

---

## 💡 Sample Data Format

Download from "📥 Input Custom Data" page or create your own:

```csv
State,Year,Literacy_Rate,GSDP_Crore,Poverty_Rate,Unemployment_Rate,Schools_per_Lakh,PTR_Primary,Population_Lakhs,Rural_Pop_Pct,Child_Labour_Rate,Enrollment_Rate
Andhra Pradesh,2024,67.70,1156620,15.8,4.5,25,25.5,491.9,73.2,1.2,42.5
Arunachal Pradesh,2024,65.38,22627,36.9,3.2,15,22.3,13.8,81.5,0.8,38.1
Assam,2024,73.18,150000,31.9,5.1,20,28.1,312.2,86.3,1.5,45.3
```

---

## 🔧 Configuration

### Streamlit Configuration (`.streamlit/config.toml`)
```toml
[server]
headless = true
port = 8501
enableXsrfProtection = true
enableCORS = true
maxUploadSize = 5
```

### Environment-Based Customization
- Configure via environment variables
- Support for development/production modes
- Docker-based deployments

---

## 📝 Installation & Setup

### Prerequisites
- Python 3.9+
- pip or conda
- 2GB RAM minimum
- 500MB disk space

### Local Installation
```bash
# Clone repository
cd nagaraju_04_may_2026

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app_dashboard.py
```

### Docker Installation
```bash
docker-compose up --build
```

---

## 🎯 Next Steps

1. **Explore Dashboard**: Navigate through all 6 pages
2. **Test Data Upload**: Use sample template
3. **Make Predictions**: Try different states and parameters
4. **Deploy Production**: Choose deployment option
5. **Monitor Performance**: Check logs and metrics

---

## 📞 Support & Troubleshooting

### Common Issues

**Port 8501 Already in Use:**
```bash
lsof -i :8501
kill -9 <PID>
```

**Module Not Found:**
```bash
pip install -r requirements.txt
```

**Docker Issues:**
```bash
docker-compose down -v
docker-compose up --build
```

See `PRODUCTION_DEPLOYMENT_GUIDE.md` for more troubleshooting.

---

## 📈 Performance Metrics

### Model Performance (Test Set)
- **Best Model**: Stacking Ensemble (R² = 0.9734)
- **Average RMSE**: 3.17%
- **F1 Score**: 0.8242 (all models)
- **Accuracy**: 82.42%

### 2026 Predictions
- **Mean Enrollment**: 63.58%
- **Range**: 33.27% - 89.38%
- **Distribution**: 8 Low, 10 Medium, 10 High states

---

## 🔄 Version History

**v1.0 (Current - May 2026)**
- ✅ 6-page interactive dashboard
- ✅ 4 ensemble models
- ✅ 2026 predictions for all states
- ✅ Custom data input (NEW)
- ✅ Production deployment ready (NEW)
- ✅ Comprehensive documentation

---

## 📄 License & Attribution

Built for educational and research purposes.

**Data Source**: Panel data of Indian states (2006-2024)  
**Models**: Scikit-Learn, XGBoost, LightGBM  
**Visualization**: Plotly, Matplotlib, Seaborn

---

## 👥 Contributors

Project by: Nagaraju  
Date: May 2026  
Status: Production Ready ✅

---

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Scikit-Learn Documentation](https://scikit-learn.org/)
- [Plotly Documentation](https://plotly.com/python/)
- [Docker Documentation](https://docs.docker.com/)
- [Python Documentation](https://www.python.org/doc/)

---

**Last Updated**: May 4, 2026  
**Status**: ✅ Production Ready & Fully Functional  
**Accessibility**: External Network Access Enabled
