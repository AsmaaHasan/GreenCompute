# GreenCompute - API Setup Guide

This guide explains how to configure external APIs for live carbon intensity data. **Note:** GreenCompute works fully without API keys using demo data, but real APIs provide accurate, live carbon intensity information.

## Table of Contents

1. [Overview](#overview)
2. [ElectricityMap Setup](#electricitymap-setup)
3. [WattTime Setup](#watttime-setup)
4. [Configuration Methods](#configuration-methods)
5. [Verification](#verification)
6. [Troubleshooting](#troubleshooting)

---

## Overview

### Supported APIs

| API | Coverage | Data Type | Free Tier | Best For |
|-----|----------|-----------|-----------|----------|
| **ElectricityMap** | 200+ zones globally | Carbon intensity (gCO2eq/kWh) | Limited zones | Global coverage |
| **WattTime** | US + 12 countries | Marginal emissions (MOER) | CAISO only | US deployments |
| **Demo Data** | 10 regions | Simulated | Always free | Testing/Development |

### When to Use API Keys

**Use Real APIs When:**
- Deploying to production
- Need accurate real-time data
- Making critical deployment decisions
- Generating compliance reports

**Use Demo Data When:**
- Development and testing
- Prototyping
- Demonstrating features
- No external API budget

---

## ElectricityMap Setup

### Step 1: Create Account

1. Visit [electricitymaps.com](https://www.electricitymaps.com/)
2. Click **"Sign Up"** or **"Get API Access"**
3. Choose your plan:
   - **Free Tier**: Non-commercial, limited zones
   - **30-day Trial**: Full features including forecasts
   - **Paid Plans**: Commercial use, global coverage

### Step 2: Get API Token

1. Log in to [portal.electricitymaps.com](https://portal.electricitymaps.com/)
2. Navigate to **"Developer Hub"** → **"API Keys"**
3. Click **"Generate New API Key"**
4. Copy your token (it looks like: `xyz123abc456...`)
5. **Save it securely** - you won't see it again!

### Step 3: Test Your Token

```bash
# Test with curl
curl 'https://api.electricitymap.org/v3/carbon-intensity/latest?zone=US-CAL-CISO' \
  -H 'auth-token: YOUR_TOKEN_HERE'
```

Expected response:
```json
{
  "zone": "US-CAL-CISO",
  "carbonIntensity": 250,
  "datetime": "2025-10-31T12:00:00.000Z"
}
```

### Step 4: Configure in GreenCompute

See [Configuration Methods](#configuration-methods) below.

### API Limits

| Plan | Requests/Day | Rate Limit | Zones |
|------|-------------|------------|-------|
| Free | 100 | 1/sec | Limited |
| Trial | 1,000 | 10/sec | All |
| Professional | 10,000+ | Custom | All |

### Supported Zones

Full list: [Electricity Maps Zones](https://api.electricitymap.org/v3/zones)

Common zones:
- `US-CAL-CISO` - California
- `US-TEX-ERCO` - Texas
- `US-MIDA-PJM` - Mid-Atlantic
- `DE` - Germany
- `FR` - France
- `GB` - United Kingdom
- `NO` - Norway

---

## WattTime Setup

### Step 1: Register Account

1. Visit [watttime.org](https://www.watttime.org/)
2. Click **"Get Started"** or **"API Access"**
3. Register via their API:

```bash
curl -X POST 'https://api2.watttime.org/v2/register' \
  -H 'Content-Type: application/json' \
  -d '{
    "username": "your-email@example.com",
    "password": "your-secure-password",
    "email": "your-email@example.com",
    "org": "Your Organization"
  }'
```

### Step 2: Verify Account

Check your email and follow the verification link.

### Step 3: Test Authentication

```bash
# Get auth token
curl 'https://api2.watttime.org/v2/login' \
  -u 'your-email@example.com:your-password'
```

Expected response:
```json
{
  "token": "abc123xyz456...",
  "user_id": "12345"
}
```

### Step 4: Test Data Access

```bash
# Get current emissions (free tier only supports CAISO_NORTH)
curl 'https://api2.watttime.org/index' \
  -H 'Authorization: Bearer YOUR_TOKEN' \
  -d 'ba=CAISO_NORTH'
```

### Step 5: Configure in GreenCompute

See [Configuration Methods](#configuration-methods) below.

### API Tiers

| Tier | Regions | Forecast | Historical | Price |
|------|---------|----------|------------|-------|
| Free | CAISO only | No | No | $0 |
| Pro | Multiple | Yes | Limited | Contact |
| Analyst | All | Yes | Yes | Contact |

### Supported Regions (Pro+)

- US: All major grid operators
- International: Mexico, Japan, Korea, Brazil, India, Chile, Peru, Turkey, etc.

---

## Configuration Methods

### Method 1: Environment Variables (Recommended)

**Linux/Mac:**
```bash
# Add to ~/.bashrc or ~/.zshrc
export ELECTRICITY_MAPS_API_TOKEN="your_token_here"
export WATT_TIME_USER="your_email@example.com"
export WATT_TIME_PASSWORD="your_password"

# Reload shell
source ~/.bashrc
```

**Windows (PowerShell):**
```powershell
$env:ELECTRICITY_MAPS_API_TOKEN="your_token_here"
$env:WATT_TIME_USER="your_email@example.com"
$env:WATT_TIME_PASSWORD="your_password"
```

**Windows (Command Prompt):**
```cmd
setx ELECTRICITY_MAPS_API_TOKEN "your_token_here"
setx WATT_TIME_USER "your_email@example.com"
setx WATT_TIME_PASSWORD "your_password"
```

### Method 2: .env File (Development)

**Create `.env` file:**
```bash
# .env
ELECTRICITY_MAPS_API_TOKEN=your_token_here
WATT_TIME_USER=your_email@example.com
WATT_TIME_PASSWORD=your_password
```

**Load with python-dotenv:**
```bash
pip install python-dotenv
```

**Add to app.py (before imports):**
```python
from dotenv import load_dotenv
load_dotenv()
```

**⚠️ IMPORTANT:** Add `.env` to `.gitignore`:
```bash
echo ".env" >> .gitignore
```

### Method 3: Replit Secrets

If deploying on Replit:

1. Open your Repl
2. Click the **Secrets** (🔒) icon in the left sidebar
3. Add secrets:
   - Key: `ELECTRICITY_MAPS_API_TOKEN`, Value: `your_token`
   - Key: `WATT_TIME_USER`, Value: `your_email`
   - Key: `WATT_TIME_PASSWORD`, Value: `your_password`
4. Secrets are automatically injected as environment variables

### Method 4: Docker Environment

**docker-compose.yml:**
```yaml
services:
  greencompute:
    build: .
    environment:
      - ELECTRICITY_MAPS_API_TOKEN=${ELECTRICITY_MAPS_API_TOKEN}
      - WATT_TIME_USER=${WATT_TIME_USER}
      - WATT_TIME_PASSWORD=${WATT_TIME_PASSWORD}
```

**Run with:**
```bash
docker-compose up
```

### Method 5: Cloud Platform Secrets

**AWS (Elastic Beanstalk):**
```bash
eb setenv ELECTRICITY_MAPS_API_TOKEN=your_token
```

**Google Cloud (Cloud Run):**
```bash
gcloud run services update greencompute \
  --update-env-vars ELECTRICITY_MAPS_API_TOKEN=your_token
```

**Azure (Container Instances):**
```bash
az container create \
  --environment-variables \
    ELECTRICITY_MAPS_API_TOKEN=your_token
```

**Heroku:**
```bash
heroku config:set ELECTRICITY_MAPS_API_TOKEN=your_token
```

---

## Verification

### Check API Configuration

**Method 1: Run the app and check logs**

```bash
streamlit run app.py --server.port 5000
```

Look for:
- ✅ `Using ElectricityMap API` (if configured)
- ⚠️ `Falling back to demo data` (if not configured)

**Method 2: Test manually**

Create `test_api.py`:
```python
import os
from carbon_api import CarbonIntensityAPI

api = CarbonIntensityAPI()
result = api.get_carbon_intensity('US-CAL-CISO', 'electricitymap')

print(f"Source: {result['source']}")
print(f"Carbon Intensity: {result['carbon_intensity']}")

if result['source'] == 'ElectricityMap':
    print("✅ API is configured correctly!")
else:
    print("⚠️ Using demo data (API not configured)")
```

Run:
```bash
python test_api.py
```

### Verify in Application

1. Start GreenCompute
2. Navigate to **Carbon Intensity Monitor**
3. Check the data source indicator:
   - **"ElectricityMap"** = Using live API
   - **"Demo Data"** = Using simulation

---

## Troubleshooting

### Issue: "Falling back to demo data"

**Cause:** API key not found or invalid

**Solutions:**
1. Check environment variable is set:
   ```bash
   echo $ELECTRICITY_MAPS_API_TOKEN
   ```
2. Verify key is correct (no extra spaces)
3. Restart terminal/application after setting env vars
4. Check API key hasn't expired

### Issue: "401 Unauthorized"

**Cause:** Invalid API token

**Solutions:**
1. Regenerate token in API portal
2. Check for typos in token
3. Verify account is active
4. Check API tier/subscription

### Issue: "429 Rate Limit Exceeded"

**Cause:** Too many requests

**Solutions:**
1. Increase cache duration in `carbon_api.py`:
   ```python
   self.cache_duration = 600  # 10 minutes instead of 5
   ```
2. Upgrade API plan
3. Reduce query frequency
4. Implement request throttling

### Issue: "Zone not available"

**Cause:** Requested zone not in your API tier

**Solutions:**
1. Check available zones for your plan
2. Upgrade to higher tier
3. Use alternative zone
4. Fall back to demo data for that region

### Issue: WattTime "Region not found"

**Cause:** Free tier only supports CAISO_NORTH

**Solutions:**
1. Use CAISO_NORTH region
2. Upgrade to Pro tier
3. Use ElectricityMap instead
4. Use demo data

---

## Best Practices

### 1. Security

- **Never commit API keys** to version control
- Use environment variables or secrets management
- Rotate keys periodically
- Use different keys for dev/staging/prod

### 2. Cost Management

- **Monitor usage** in API dashboard
- Set up billing alerts
- Use caching aggressively
- Implement rate limiting

### 3. Reliability

- **Implement fallbacks** (already done in `carbon_api.py`)
- Handle API errors gracefully
- Cache responses
- Monitor API status

### 4. Performance

- **Cache aggressively**: Carbon data doesn't change frequently
- Batch requests when possible
- Use webhooks if available (ElectricityMap)
- Consider CDN for static forecast data

---

## API Comparison

### When to Use ElectricityMap

✅ **Best For:**
- Global deployments
- Lifecycle emissions (full picture)
- Forecast data (24-72 hours)
- Renewable energy percentage

✅ **Advantages:**
- 200+ zones worldwide
- Detailed energy mix data
- Good documentation
- Reliable service

❌ **Limitations:**
- Cost for commercial use
- Free tier is limited

### When to Use WattTime

✅ **Best For:**
- US-focused deployments
- Marginal emissions (immediate impact)
- Automated demand response
- Integration with US grid systems

✅ **Advantages:**
- Free tier (CAISO)
- Focus on marginal emissions
- Good US coverage (Pro tier)

❌ **Limitations:**
- Limited free tier
- US-centric
- Less global coverage

---

## Support

### API Provider Support

**ElectricityMap:**
- Documentation: [docs.electricitymaps.com](https://docs.electricitymaps.com/)
- Support: support@electricitymaps.com
- Status: [status.electricitymaps.com](https://status.electricitymaps.com/)

**WattTime:**
- Documentation: [docs.watttime.org](https://docs.watttime.org/)
- Support: dev@watttime.org
- Status: Check API endpoint

### GreenCompute Support

- GitHub Issues: For integration problems
- Documentation: Check DEPLOYMENT.md
- Architecture: See ARCHITECTURE.md

---

## Appendix

### Example: Complete Setup Script

```bash
#!/bin/bash
# setup_apis.sh

echo "GreenCompute API Setup"
echo "====================="
echo ""

# ElectricityMap
read -p "Enter ElectricityMap API token (or press Enter to skip): " em_token
if [ ! -z "$em_token" ]; then
    echo "export ELECTRICITY_MAPS_API_TOKEN='$em_token'" >> ~/.bashrc
    echo "✅ ElectricityMap configured"
fi

# WattTime
read -p "Enter WattTime username (or press Enter to skip): " wt_user
if [ ! -z "$wt_user" ]; then
    read -sp "Enter WattTime password: " wt_pass
    echo ""
    echo "export WATT_TIME_USER='$wt_user'" >> ~/.bashrc
    echo "export WATT_TIME_PASSWORD='$wt_pass'" >> ~/.bashrc
    echo "✅ WattTime configured"
fi

echo ""
echo "Configuration complete!"
echo "Run: source ~/.bashrc"
echo "Then: streamlit run app.py --server.port 5000"
```

Make executable and run:
```bash
chmod +x setup_apis.sh
./setup_apis.sh
```

---

**Last Updated**: October 31, 2025
**Compatible With**: GreenCompute v1.0.0
