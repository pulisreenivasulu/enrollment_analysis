# Public Deployment Guide: School Enrollment Forecasting Dashboard

## Overview
This guide provides step-by-step instructions to deploy the School Enrollment Forecasting Dashboard to public cloud platforms.

## Option 1: Streamlit Cloud (Recommended - FREE)

### Steps:
1. **Create GitHub Repository**
   - Push your project to GitHub: https://github.com/new
   - Ensure `app_dashboard.py`, `requirements.txt`, and `models/` are in repo

2. **Deploy on Streamlit Cloud**
   ```bash
   # Go to https://share.streamlit.io
   # Sign in with GitHub
   # Click "New App"
   # Connect GitHub repository
   # Select branch: main
   # Set Main file path: app_dashboard.py
   # Deploy!
   ```

3. **Public URL**: Your app will be available at:
   `https://[your-username]-[repo-name].streamlit.app`

4. **Share & Embed**
   - Share direct link on social media
   - Embed in websites using iframe: `<iframe src="https://[your-app].streamlit.app" height="600px" width="100%"></iframe>`

---

## Option 2: AWS EC2 + Streamlit (Production-Grade)

### Prerequisites:
- AWS Account with EC2 access
- Ubuntu 20.04 LTS instance (t2.micro free tier eligible)

### Steps:

```bash
# 1. SSH into EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# 2. Install dependencies
sudo apt-get update
sudo apt-get install python3-pip python3-venv git -y

# 3. Clone repository
git clone https://github.com/yourusername/enrollment-dashboard.git
cd enrollment-dashboard

# 4. Create virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Create systemd service
sudo nano /etc/systemd/system/streamlit.service
```

Add to systemd service file:
```ini
[Unit]
Description=Streamlit App
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/enrollment-dashboard
ExecStart=/home/ubuntu/enrollment-dashboard/venv/bin/streamlit run app_dashboard.py --server.port=80 --server.address=0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# 6. Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable streamlit
sudo systemctl start streamlit
sudo systemctl status streamlit

# 7. Configure security group
# In AWS Console: Allow inbound traffic on port 80 (HTTP)
```

Public URL: `http://your-ec2-public-ip`

---

## Option 3: Heroku (Deprecated - Paid Alternative)

### Alternative: Railway.app (Similar to Heroku)

```bash
# 1. Install Railway CLI
npm install -g railway

# 2. Login
railway login

# 3. Initialize project
railway init

# 4. Deploy
railway up

# Your app will be available at:
# https://[project-name].up.railway.app
```

---

## Option 4: Docker + Any Cloud Platform

### Create Dockerfile:
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
COPY models/ models/
COPY data/ data/

EXPOSE 8501

CMD ["streamlit", "run", "app_dashboard.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run Locally:
```bash
docker build -t enrollment-dashboard .
docker run -p 8501:8501 enrollment-dashboard
```

### Deploy to Cloud:
- **Google Cloud Run**: Upload Docker image to GCR, deploy as Cloud Run service
- **Azure Container Instances**: Push to ACR, deploy as ACI
- **DigitalOcean App Platform**: Connect GitHub repo, automatic deployment

---

## Performance Optimization for Public Deployment

### 1. Model Caching
Add to top of `app_dashboard.py`:
```python
import streamlit as st

@st.cache_resource
def load_models():
    models = {}
    for model_file, model_name in zip(model_files, model_names):
        models[model_name] = joblib.load(f'models/{model_file}')
    return models

@st.cache_data
def load_data():
    return pd.read_csv('data/panel_data_processed.csv')
```

### 2. Data Compression
```bash
# Compress CSV files
gzip -k data/panel_data_processed.csv
# In Python: use pd.read_csv(..., compression='gzip')
```

### 3. Model Quantization
```python
# Convert models to ONNX format for faster inference
import skl2onnx
# Reduces model size by 50-70%
```

### 4. CDN for Static Assets
- Upload chart images to AWS S3 or Cloudflare
- Link directly instead of generating on-the-fly

---

## Monitoring & Maintenance

### 1. Application Monitoring
```python
# Add to app_dashboard.py for error tracking
import sentry_sdk

sentry_sdk.init("your-sentry-dsn")

try:
    # app code
except Exception as e:
    sentry_sdk.capture_exception(e)
```

### 2. Usage Analytics
- Streamlit Cloud: Built-in analytics dashboard
- AWS CloudWatch: Monitor EC2 logs
- Google Analytics: Add tracking to webpage

### 3. Regular Updates
```bash
# Update data monthly
0 0 1 * * /home/ubuntu/enrollment-dashboard/update_data.py

# Retrain models quarterly
0 0 1 */3 * /home/ubuntu/enrollment-dashboard/retrain_models.py
```

---

## SSL/HTTPS Setup

### Using Nginx Reverse Proxy (EC2):
```bash
sudo apt-get install nginx certbot python3-certbot-nginx -y
sudo certbot certonly --standalone -d yourdomain.com
```

Create `/etc/nginx/sites-available/streamlit`:
```nginx
server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

---

## Cost Comparison

| Platform | Setup | Monthly | Suitable For |
|----------|-------|---------|--------------|
| Streamlit Cloud | Free | Free | Small projects, demos |
| AWS EC2 t2.micro | Free setup | $0-10 | Production, custom control |
| Railway.app | Free setup | $5-50 | Startups, moderate traffic |
| Heroku | Free setup | $7-100+ | Legacy, paid tier |
| Google Cloud Run | Free setup | $0.20/million req | Serverless, scalable |

---

## Troubleshooting

### Issue: Models too large, deployment fails
**Solution**: 
- Use model quantization/compression
- Split models into separate microservices
- Use cloud storage (S3) to load models on-demand

### Issue: Slow predictions on first request
**Solution**:
- Pre-warm models: Run dummy predictions on startup
- Use model caching with `@st.cache_resource`
- Increase instance size/memory

### Issue: Data privacy concerns
**Solution**:
- Host on-premise with private cloud (AWS VPC)
- Use data masking for sensitive states
- Implement role-based access control

---

## Next Steps

1. Choose deployment platform (Streamlit Cloud recommended for simplicity)
2. Set up GitHub repository
3. Deploy and test
4. Share public link
5. Monitor performance
6. Plan model updates

For support: nagaraju@bitshyd.ac.in
