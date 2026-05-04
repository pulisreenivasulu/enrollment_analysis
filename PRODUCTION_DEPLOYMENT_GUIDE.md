# Panel Data Enrollment Analysis System - Production Deployment Guide

## Overview
This guide provides instructions for deploying the Panel Data Enrollment Analysis & Prediction System in production environments, accessible from outside the local network.

## Quick Start - Local Testing with External Access

```bash
# Option 1: Using the deployment script
python deploy_production.py --host 0.0.0.0 --port 8501

# Option 2: Direct streamlit command
streamlit run app_dashboard.py --server.headless true --server.port 8501 --server.address 0.0.0.0
```

Then access the application at: `http://<YOUR_IP>:8501`

---

## Deployment Options

### 1. Docker (Recommended)

#### Prerequisites
- Docker installed and running
- Docker Compose (optional, for easier management)

#### Using Docker Compose (Easiest)

```bash
# Build and run the application
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the application
docker-compose down
```

Access at: `http://localhost:8501`

#### Using Docker Directly

```bash
# Build image
docker build -t enrollment-analysis:latest .

# Run container
docker run -d \
  --name enrollment-app \
  -p 8501:8501 \
  -e STREAMLIT_SERVER_HEADLESS=true \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/models:/app/models \
  enrollment-analysis:latest

# View logs
docker logs -f enrollment-app

# Stop container
docker stop enrollment-app
```

Access at: `http://localhost:8501`

---

### 2. Cloud Platforms

#### AWS EC2

```bash
# 1. SSH into your EC2 instance
ssh -i your-key.pem ec2-user@your-ec2-ip

# 2. Install Python and dependencies
sudo yum install -y python3 python3-pip git
git clone <your-repo-url>
cd <project-directory>

# 3. Install Python packages
pip3 install -r requirements.txt

# 4. Run the application (using screen for background execution)
screen -S streamlit
python3 -m streamlit run app_dashboard.py \
  --server.headless true \
  --server.port 8501 \
  --server.address 0.0.0.0
# Press Ctrl+A then D to detach from screen

# 5. Configure security group to allow port 8501 from your IP
```

Access at: `http://your-ec2-public-ip:8501`

#### Heroku

```bash
# 1. Create Procfile
echo "web: streamlit run app_dashboard.py --server.headless true --server.port \$PORT --server.address 0.0.0.0" > Procfile

# 2. Create requirements.txt (already exists)

# 3. Deploy
heroku login
heroku create your-app-name
git push heroku main

# 4. View logs
heroku logs --tail
```

Access at: `https://your-app-name.herokuapp.com`

#### Google Cloud Run

```bash
# 1. Build and push to Container Registry
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/enrollment-app

# 2. Deploy to Cloud Run
gcloud run deploy enrollment-app \
  --image gcr.io/YOUR_PROJECT_ID/enrollment-app \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8501

# 3. Set environment variables
gcloud run services update enrollment-app \
  --set-env-vars STREAMLIT_SERVER_HEADLESS=true,STREAMLIT_SERVER_ENABLECORS=true
```

Access at: Generated Cloud Run URL

#### Azure App Service

```bash
# 1. Create container registry (if needed)
az acr create --resource-group myResourceGroup --name myregistry --sku Basic

# 2. Build and push image
az acr build --registry myregistry --image enrollment-app:latest .

# 3. Create App Service Plan
az appservice plan create --name myAppServicePlan --resource-group myResourceGroup --sku B1 --is-linux

# 4. Create Web App
az webapp create --resource-group myResourceGroup \
  --plan myAppServicePlan \
  --name my-enrollment-app \
  --deployment-container-image-name-user myregistry.azurecr.io/enrollment-app:latest

# 5. Configure container settings
az webapp config container set --name my-enrollment-app \
  --resource-group myResourceGroup \
  --docker-custom-image-name myregistry.azurecr.io/enrollment-app:latest \
  --docker-registry-server-url https://myregistry.azurecr.io
```

Access at: `https://my-enrollment-app.azurewebsites.net`

---

### 3. Linux Server (VPS/Dedicated)

```bash
# 1. Install system dependencies
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv git nginx

# 2. Clone repository
cd /opt
sudo git clone <your-repo-url>
cd <project-directory>

# 3. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create systemd service file
sudo nano /etc/systemd/system/streamlit-app.service

# 6. Add service configuration:
[Unit]
Description=Streamlit Enrollment Analysis App
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/<project-directory>
ExecStart=/opt/<project-directory>/venv/bin/python -m streamlit run app_dashboard.py --server.headless true --server.port 8501 --server.address 0.0.0.0
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target

# 7. Start service
sudo systemctl daemon-reload
sudo systemctl start streamlit-app
sudo systemctl enable streamlit-app

# 8. Configure Nginx as reverse proxy
sudo nano /etc/nginx/sites-available/default

# 9. Add nginx configuration:
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name _;
    
    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}

# 10. Test and restart nginx
sudo nginx -t
sudo systemctl restart nginx
```

Access at: `http://your-server-ip`

---

## Security Considerations

### For Production Deployment:

1. **Enable HTTPS/SSL**
   ```bash
   # Using Let's Encrypt with Certbot
   sudo certbot certonly --standalone -d your-domain.com
   ```

2. **Add Authentication**
   ```python
   # Add to app_dashboard.py if needed
   import streamlit_authenticator as stauth
   ```

3. **Environment Variables**
   ```bash
   # Store sensitive data in environment variables
   export DATABASE_URL="..."
   export API_KEY="..."
   ```

4. **Rate Limiting & DDoS Protection**
   - Use Cloudflare or similar service
   - Configure firewall rules

5. **Data Security**
   - Validate all file uploads
   - Sanitize user inputs
   - Use secure file permissions (644 for files, 755 for directories)

6. **Monitoring & Logging**
   ```bash
   # View application logs
   docker logs -f enrollment-app
   journalctl -u streamlit-app -f
   ```

---

## Configuration Files

### `.streamlit/config.toml`
Main Streamlit configuration for production:
- Headless mode: true
- CORS enabled: true
- Max upload size: 5 MB
- Error details: enabled for debugging

### `requirements.txt`
Python dependencies:
```
streamlit>=1.28.0
pandas>=1.5.0
numpy>=1.23.0
scikit-learn>=1.3.0
xgboost>=2.0.0
lightgbm>=4.0.0
plotly>=5.14.0
matplotlib>=3.7.0
seaborn>=0.12.0
joblib>=1.3.0
```

---

## Performance Optimization

### For Production:

1. **Enable Caching**
   ```python
   @st.cache_resource
   def load_models():
       # Load models once and reuse
       pass
   ```

2. **Reduce Initial Load**
   - Cache large datasets
   - Use lazy loading for visualizations

3. **Monitor Resource Usage**
   ```bash
   docker stats enrollment-app
   ```

4. **Scale Horizontally**
   - Use load balancer (Nginx, HAProxy)
   - Run multiple instances behind reverse proxy

---

## Troubleshooting

### Application won't start
```bash
# Check logs
docker logs enrollment-app
# or
journalctl -u streamlit-app -n 50

# Verify port is available
lsof -i :8501
```

### Port already in use
```bash
# Find process using port 8501
lsof -i :8501

# Kill process
kill -9 <PID>
```

### Slow performance
```bash
# Check resource usage
docker stats
# or
top -p $(pgrep -f streamlit)

# Increase available resources in docker-compose.yml
```

### File upload issues
- Check permissions: `chmod 777 /app/uploads`
- Verify disk space: `df -h`
- Check file size limits in config.toml

---

## Maintenance

### Regular Tasks:

1. **Monitor Logs**
   ```bash
   docker logs -f enrollment-app --tail 100
   ```

2. **Update Dependencies**
   ```bash
   pip list --outdated
   pip install --upgrade -r requirements.txt
   ```

3. **Backup Data**
   ```bash
   tar -czf backup_$(date +%Y%m%d).tar.gz data/ models/
   ```

4. **Check Health**
   ```bash
   curl http://your-server:8501/_stcore/health
   ```

---

## Support & Documentation

- Streamlit Docs: https://docs.streamlit.io/
- Docker Docs: https://docs.docker.com/
- Cloud Platform Docs: Check respective platform documentation

---

**Last Updated**: May 2026
