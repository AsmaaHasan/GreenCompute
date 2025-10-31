# GreenCompute - Quick Start Guide

Get GreenCompute up and running in 5 minutes!

## 🚀 Installation (2 minutes)

### Prerequisites

- Python 3.11+ ([Download](https://www.python.org/downloads/))
- pip (comes with Python)

### Steps

```bash
# 1. Clone or download the project
git clone <repository-url>
cd greencompute

# 2. Install dependencies
pip install streamlit plotly pandas numpy requests scikit-learn folium streamlit-folium

# 3. Run the application
streamlit run app.py --server.port 5000

# 4. Open in browser
# Navigate to: http://localhost:5000
```

That's it! GreenCompute is now running with demo data.

---

## 🎯 First Steps (3 minutes)

### 1. Analyze Your First Code

1. Click **"Code Scanner"** in the sidebar
2. Click the **"Paste Code"** tab
3. Paste this sample code:

```python
def inefficient_function():
    result = ""
    for i in range(1000):
        for j in range(1000):
            result += str(i) + str(j)
    return result
```

4. Click **"Analyze Code"**
5. See your Carbon Score and optimization suggestions!

### 2. Check Carbon Intensity

1. Click **"Carbon Intensity Monitor"** in the sidebar
2. Select a region (e.g., "California")
3. View current carbon intensity
4. Try the **Emissions Calculator** at the bottom

### 3. Find Optimal Deployment Time

1. Click **"Deployment Scheduler"** in the sidebar
2. Select:
   - Region: "California (CAISO)"
   - Workload Type: "ML Training"
   - Duration: 2 hours
3. Click **"Get Recommendations"**
4. See when to deploy for minimum carbon emissions!

### 4. Track Your Progress

1. Analyze a few more code samples
2. Click **"Analytics"** in the sidebar
3. View your carbon score trends over time

---

## 📚 What's Next?

### Learn More

- **Full Documentation**: See [README.md](README.md)
- **Deployment Guide**: See [DEPLOYMENT.md](DEPLOYMENT.md)
- **Architecture Details**: See [ARCHITECTURE.md](ARCHITECTURE.md)
- **API Setup** (Optional): See [API_SETUP.md](API_SETUP.md)

### Optional Enhancements

**1. Connect Real APIs** (for live data)
- Get ElectricityMap API key ([electricitymaps.com](https://www.electricitymaps.com/))
- Follow [API_SETUP.md](API_SETUP.md) guide

**2. Deploy to Production**
- Docker deployment
- Cloud platforms (AWS, GCP, Azure)
- Replit (easiest)
- See [DEPLOYMENT.md](DEPLOYMENT.md)

---

## 🆘 Troubleshooting

### App won't start?

```bash
# Check Python version (must be 3.11+)
python --version

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Try with explicit Python 3
python3 -m streamlit run app.py --server.port 5000
```

### Port already in use?

```bash
# Use a different port
streamlit run app.py --server.port 8501
```

### Import errors?

```bash
# Make sure you're in the project directory
cd /path/to/greencompute

# Install missing packages
pip install streamlit plotly pandas
```

---

## 💡 Tips

1. **Demo Data Works Great** - No API keys needed to try all features
2. **Start Small** - Analyze short code snippets first
3. **Explore Regions** - Different regions have different carbon intensities
4. **Try Different Workloads** - ML training vs CI/CD has different multipliers
5. **Use Analytics** - Track your improvement over time

---

## 🎓 Understanding Your Results

### Carbon Score Grades

- **90-100 (A)**: Excellent - Highly efficient code
- **75-89 (B)**: Good - Minor optimizations possible
- **60-74 (C)**: Average - Several improvements recommended
- **40-59 (D)**: Below Average - Significant optimizations needed
- **0-39 (F)**: Poor - Major refactoring required

### Common Issues Detected

- **Nested Loops**: O(n²) complexity - consider vectorization
- **String Concatenation**: Use `join()` or f-strings instead of `+=`
- **Recursion**: Consider iterative approaches or memoization
- **High Complexity**: Break large functions into smaller ones

### Carbon Savings

The scheduler shows potential savings like:
- **20% reduction** = Deploy at a better time
- **Emissions saved**: kg of CO₂ prevented
- **Equivalent**: Trees needed or car miles driven

---

## 📖 Key Concepts

### What is Carbon Intensity?

The amount of CO₂ emitted per unit of electricity generated, measured in grams of CO₂ equivalent per kilowatt-hour (gCO2eq/kWh).

**Lower is better!**
- **< 200**: Low (lots of renewables)
- **200-400**: Medium
- **> 400**: High (mostly fossil fuels)

### Why Schedule Deployments?

Grid carbon intensity varies by time of day:
- **Daytime**: Often lower (solar energy)
- **Evening**: Often higher (peak demand, fossil backup)

By deploying when intensity is lowest, you reduce your carbon footprint **without changing any code!**

### How Code Efficiency Helps

Efficient code:
- Uses less CPU time
- Consumes less energy
- Produces less CO₂
- Saves money on compute costs

A 20% efficiency improvement = 20% less energy = 20% less carbon!

---

## 🔗 Quick Links

- **Main Docs**: [README.md](README.md)
- **Deploy**: [DEPLOYMENT.md](DEPLOYMENT.md)
- **APIs**: [API_SETUP.md](API_SETUP.md)
- **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)

---

## 🌱 Join the Movement

GreenCompute is part of the sustainable software movement. Every optimization counts!

**Track your impact:**
- Code scans completed: ___
- Average carbon score: ___
- Total emissions saved: ___ kg CO₂

---

**Ready to reduce your carbon footprint? Start analyzing your code now!**

Run: `streamlit run app.py --server.port 5000`
