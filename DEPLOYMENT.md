# GreenCompute Deployment Guide

This guide covers multiple deployment options for GreenCompute, from local development to production cloud deployment.

## Table of Contents

1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Cloud Deployment](#cloud-deployment)
4. [Replit Deployment](#replit-deployment)
5. [Traditional Server](#traditional-server)
6. [Environment Configuration](#environment-configuration)
7. [Troubleshooting](#troubleshooting)

---

## Local Development

### Requirements

- Python 3.11 or higher
- 4GB RAM minimum
- Modern web browser

### Steps

1. **Clone and navigate to project**
```bash
git clone <repository-url>
cd greencompute
```

2. **Create virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py --server.port 5000
```

5. **Access the app**
Open `http://localhost:5000` in your browser

---

## Docker Deployment

### Dockerfile

Create a `Dockerfile` in your project root:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl --fail http://localhost:5000/_stcore/health || exit 1

# Run the application
CMD ["streamlit", "run", "app.py", "--server.port=5000", "--server.address=0.0.0.0"]
```

### Build and Run

```bash
# Build the image
docker build -t greencompute:latest .

# Run the container
docker run -p 5000:5000 \
  -e ELECTRICITY_MAPS_API_TOKEN=your_token_here \
  greencompute:latest
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  greencompute:
    build: .
    ports:
      - "5000:5000"
    environment:
      - ELECTRICITY_MAPS_API_TOKEN=${ELECTRICITY_MAPS_API_TOKEN}
      - WATT_TIME_USER=${WATT_TIME_USER}
      - WATT_TIME_PASSWORD=${WATT_TIME_PASSWORD}
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

Run with:
```bash
docker-compose up -d
```

---

## Cloud Deployment

### AWS (Elastic Beanstalk)

1. **Install AWS CLI and EB CLI**
```bash
pip install awsebcli
```

2. **Initialize EB application**
```bash
eb init -p docker greencompute
```

3. **Create environment and deploy**
```bash
eb create greencompute-env
eb deploy
```

4. **Set environment variables**
```bash
eb setenv ELECTRICITY_MAPS_API_TOKEN=your_token
```

5. **Open application**
```bash
eb open
```

### Google Cloud Platform (Cloud Run)

1. **Build and push container**
```bash
# Set project
gcloud config set project YOUR_PROJECT_ID

# Build image
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/greencompute

# Deploy to Cloud Run
gcloud run deploy greencompute \
  --image gcr.io/YOUR_PROJECT_ID/greencompute \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 5000
```

2. **Set environment variables**
```bash
gcloud run services update greencompute \
  --update-env-vars ELECTRICITY_MAPS_API_TOKEN=your_token
```

### Azure (Container Instances)

1. **Create container registry**
```bash
az acr create --resource-group myResourceGroup \
  --name greencomputeregistry --sku Basic
```

2. **Build and push**
```bash
az acr build --registry greencomputeregistry \
  --image greencompute:v1 .
```

3. **Deploy container**
```bash
az container create --resource-group myResourceGroup \
  --name greencompute \
  --image greencomputeregistry.azurecr.io/greencompute:v1 \
  --dns-name-label greencompute-app \
  --ports 5000 \
  --environment-variables \
    ELECTRICITY_MAPS_API_TOKEN=your_token
```

### Heroku

1. **Create Procfile**
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. **Deploy**
```bash
heroku create greencompute-app
heroku config:set ELECTRICITY_MAPS_API_TOKEN=your_token
git push heroku main
```

---

## Replit Deployment

GreenCompute is optimized for Replit deployment.

### Initial Setup (Already Done)

1. The project includes `.replit` configuration
2. Workflow configured for Streamlit on port 5000
3. Dependencies managed via `requirements.txt`

### Running on Replit

1. **Open the project in Replit**
2. **Click "Run"** - the workflow will automatically:
   - Install dependencies
   - Start Streamlit on port 5000
   - Open the web preview

### Publishing on Replit

1. Click the **"Publish"** button in the Replit interface
2. Configure your deployment:
   - Choose a subdomain or custom domain
   - Set environment variables if needed
   - Configure resources (CPU/Memory)
3. Click **"Deploy"**
4. Your app will be live at `your-app.replit.app`

### Environment Variables on Replit

1. Open **Secrets** tab (🔒 icon)
2. Add secrets:
   - `ELECTRICITY_MAPS_API_TOKEN`
   - `WATT_TIME_USER`
   - `WATT_TIME_PASSWORD`
3. Secrets are automatically injected as environment variables

---

## Traditional Server

### Ubuntu/Debian Server

1. **Install Python and dependencies**
```bash
sudo apt update
sudo apt install python3.11 python3-pip nginx
```

2. **Clone and setup application**
```bash
cd /var/www
sudo git clone <repository-url> greencompute
cd greencompute
sudo pip3 install -r requirements.txt
```

3. **Create systemd service**

Create `/etc/systemd/system/greencompute.service`:

```ini
[Unit]
Description=GreenCompute Streamlit Application
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/greencompute
Environment="PATH=/usr/bin"
Environment="ELECTRICITY_MAPS_API_TOKEN=your_token_here"
ExecStart=/usr/bin/streamlit run app.py --server.port 5000 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

4. **Start and enable service**
```bash
sudo systemctl daemon-reload
sudo systemctl start greencompute
sudo systemctl enable greencompute
```

5. **Configure Nginx reverse proxy**

Create `/etc/nginx/sites-available/greencompute`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

6. **Enable site and restart Nginx**
```bash
sudo ln -s /etc/nginx/sites-available/greencompute /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## Environment Configuration

### Required Environment Variables

None - the application works fully with demo data.

### Optional Environment Variables

For live carbon intensity data:

```bash
# ElectricityMap (preferred)
export ELECTRICITY_MAPS_API_TOKEN="your_token_here"

# WattTime (alternative)
export WATT_TIME_USER="your_username"
export WATT_TIME_PASSWORD="your_password"
```

### Creating .env File (Development)

Create `.env` in project root:

```bash
ELECTRICITY_MAPS_API_TOKEN=your_token_here
WATT_TIME_USER=your_username
WATT_TIME_PASSWORD=your_password
```

**Note:** Never commit `.env` files to version control!

---

## Troubleshooting

### Common Issues

#### Port Already in Use

```bash
# Find process using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>
```

#### Dependencies Not Installing

```bash
# Upgrade pip
pip install --upgrade pip

# Install with verbose output
pip install -r requirements.txt -v
```

#### Application Won't Start

```bash
# Check Python version
python --version  # Should be 3.11+

# Check Streamlit installation
streamlit --version

# Run with debug mode
streamlit run app.py --server.port 5000 --logger.level=debug
```

#### Memory Issues

Increase available memory or reduce cache duration in `carbon_api.py`:

```python
self.cache_duration = 600  # Increase from 300 to 600 seconds
```

### Performance Optimization

1. **Enable caching**
   - Already implemented in `carbon_api.py`
   - Adjust `cache_duration` as needed

2. **Reduce forecast window**
   - Modify `forecast_hours` parameter in scheduler calls

3. **Use production server**
   ```bash
   # Install gunicorn
   pip install gunicorn
   
   # Run with gunicorn (for non-Streamlit apps)
   # Streamlit has built-in production server
   ```

### Health Monitoring

Check application health:

```bash
# Streamlit health endpoint
curl http://localhost:5000/_stcore/health

# Application logs
tail -f /var/log/greencompute/app.log
```

---

## Security Best Practices

1. **Never expose API keys in code**
   - Use environment variables
   - Use secrets management (AWS Secrets Manager, etc.)

2. **Use HTTPS in production**
   - Configure SSL certificates
   - Use Let's Encrypt for free certificates

3. **Firewall configuration**
   ```bash
   sudo ufw allow 80/tcp
   sudo ufw allow 443/tcp
   sudo ufw enable
   ```

4. **Keep dependencies updated**
   ```bash
   pip list --outdated
   pip install --upgrade -r requirements.txt
   ```

---

## Support

For deployment issues:
- Check application logs
- Review Streamlit documentation
- Open an issue on GitHub
- Consult cloud provider documentation

---

**Need help?** Open an issue with:
- Deployment platform
- Error messages
- Configuration details
- Steps to reproduce
