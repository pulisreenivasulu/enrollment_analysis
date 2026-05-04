# Quick Start Guide - Data Input & Production Deployment

## 🚀 Running the Application Right Now

```bash
# The app is currently running at:
# Local:    http://localhost:8501
# Network:  http://192.168.0.165:8501  
# External: http://124.123.141.152:8501
```

---

## 📥 Using the New Data Input Feature

### Step 1: Access the Page
- Click "📥 Input Custom Data" in the left sidebar

### Step 2: Get Template
- Review the sample data displayed
- Click "📥 Download Sample Template" button
- Opens `sample_data_template.csv`

### Step 3: Prepare Your Data
- Fill your data following the exact same format
- Use state names as shown in sample
- Include all 12 required columns:
  - State, Year, Literacy_Rate, GSDP_Crore, Poverty_Rate
  - Unemployment_Rate, Schools_per_Lakh, PTR_Primary
  - Population_Lakhs, Rural_Pop_Pct, Child_Labour_Rate, Enrollment_Rate

### Step 4: Upload Data
- Click "Choose a CSV file"
- Select your prepared CSV file
- System validates format automatically

### Step 5: Review Data
- See preview table of uploaded data
- Check data statistics
- All column values verified within valid ranges

### Step 6: Make Predictions
- Go to "🔮 Make Predictions" page
- Your uploaded data is available
- Select state and make predictions

---

## 🌐 Accessing from Outside Your Network

### Direct Access
```
http://124.123.141.152:8501
```

### Using IP Address
1. Find your machine's IP: Run `ipconfig` in terminal
2. Share: `http://<YOUR_IP>:8501`

### Using Domain (Optional)
1. Set up domain pointing to your IP
2. Configure SSL certificate (recommended)
3. Access via: `http://yourdomain.com`

---

## 📦 Deployment Options (Choose One)

### Option 1: Simple Start Script
```bash
python deploy_production.py
```

### Option 2: Docker (Recommended for Production)
```bash
docker-compose up --build
```

### Option 3: Direct Command
```bash
streamlit run app_dashboard.py --server.address 0.0.0.0 --server.port 8501
```

---

## 📋 Sample Data Format

Create a CSV file with these columns:

| State | Year | Literacy_Rate | GSDP_Crore | Poverty_Rate | Unemployment_Rate | Schools_per_Lakh | PTR_Primary | Population_Lakhs | Rural_Pop_Pct | Child_Labour_Rate | Enrollment_Rate |
|-------|------|---------------|-----------|--------------|-------------------|------------------|-------------|------------------|----------------|-------------------|-----------------|
| Andhra Pradesh | 2024 | 67.70 | 1156620 | 15.8 | 4.5 | 25 | 25.5 | 491.9 | 73.2 | 1.2 | 42.5 |
| Arunachal Pradesh | 2024 | 65.38 | 22627 | 36.9 | 3.2 | 15 | 22.3 | 13.8 | 81.5 | 0.8 | 38.1 |
| Assam | 2024 | 73.18 | 150000 | 31.9 | 5.1 | 20 | 28.1 | 312.2 | 86.3 | 1.5 | 45.3 |

---

## ⚙️ Typical Parameter Ranges

Use these as reference when preparing data:

```
Literacy_Rate:       30-99 (%)
GSDP_Crore:          5000-5000000 (₹)
Poverty_Rate:        0-50 (%)
Unemployment_Rate:   0-20 (%)
Schools_per_Lakh:    5-50
PTR_Primary:         10-100
Population_Lakhs:    10-5000 (Lakhs)
Rural_Pop_Pct:       5-95 (%)
Child_Labour_Rate:   0-10 (%)
Enrollment_Rate:     0-100 (%) [Target]
```

---

## 🔒 Security Notes

- ✅ File upload limited to 5 MB
- ✅ Only CSV format accepted
- ✅ All data validated before use
- ✅ CORS enabled for API access
- ⚠️ Consider using HTTPS in production
- ⚠️ Restrict access if sensitive data used

---

## 📊 What Happens After Upload

1. System validates CSV format
2. Checks all required columns present
3. Displays data preview table
4. Shows statistical summary
5. Data stored temporarily in session
6. Available for predictions
7. Can make multiple uploads per session

---

## 🎯 Troubleshooting

### Upload Shows Error
- Check all 12 columns are present
- Verify column names match exactly
- Ensure file is valid CSV format

### Application Won't Start
- Check port 8501 is not in use: `netstat -ano | findstr :8501`
- Verify Python virtual environment activated
- Check internet connection for initial load

### Can't Access from External IP
- Verify firewall allows port 8501
- Check router port forwarding (if needed)
- Ensure application is running on 0.0.0.0

---

## 📖 More Information

- Full Guide: See `PRODUCTION_DEPLOYMENT_GUIDE.md`
- Features: See `FEATURES_AND_DEPLOYMENT_GUIDE.md`
- Configuration: See `.streamlit/config.toml`

---

**Quick Links:**
- [Streamlit Docs](https://docs.streamlit.io/)
- [Docker Docs](https://docs.docker.com/)
- [Python Docs](https://www.python.org/doc/)

**Status**: ✅ Ready to Use
