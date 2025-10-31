# GreenCompute - File Guide

A simple explanation of what each file does and why it exists.

## 📁 Project Structure

```
greencompute/
├── 📄 Core Application Files
│   ├── app.py
│   ├── code_analyzer.py
│   ├── carbon_api.py
│   └── scheduler.py
│
├── 📄 Configuration Files
│   └── .streamlit/config.toml
│
├── 📄 Documentation Files
│   ├── README.md
│   ├── QUICKSTART.md
│   ├── DEPLOYMENT.md
│   ├── ARCHITECTURE.md
│   ├── API_SETUP.md
│   ├── FILE_GUIDE.md (this file)
│   └── replit.md
│
└── 📄 Other Files
    ├── requirements.txt
    └── .gitignore (recommended)
```

---

## Core Application Files

### `app.py` (602 lines)

**What it does:**
The main application file that creates the user interface and handles all user interactions.

**Key features:**
- Creates the multi-page dashboard (Dashboard, Code Scanner, Monitor, Scheduler, Analytics)
- Handles file uploads and code input
- Displays charts and visualizations
- Manages navigation between pages
- Stores analysis history during your session

**When to edit:**
- Adding new pages
- Changing UI layout or styling
- Modifying visualizations
- Adding new interactive features

**Dependencies it uses:**
```python
streamlit      # Web interface framework
plotly         # Interactive charts
pandas         # Data tables
datetime       # Time handling
```

**Key components:**
- Lines 1-51: Setup, imports, and session state
- Lines 53-114: Helper function for displaying results
- Lines 116-194: Dashboard page
- Lines 196-226: Code Scanner page
- Lines 228-330: Carbon Intensity Monitor page
- Lines 332-467: Deployment Scheduler page
- Lines 469-594: Analytics page

---

### `code_analyzer.py` (176 lines)

**What it does:**
Analyzes Python code to find energy-inefficient patterns and calculates a carbon score.

**How it works:**
1. Parses your code into an Abstract Syntax Tree (AST) - like a diagram of your code
2. Looks for common inefficiency patterns
3. Counts problems and calculates metrics
4. Gives you a score from 0-100 and suggests improvements

**What it detects:**
- Nested loops (loops inside loops) → slow and energy-intensive
- Recursive functions → can use lots of memory
- String concatenation in loops → inefficient memory usage
- Global variables → poor practice
- High complexity → hard to maintain and optimize

**Output example:**
```python
{
    'carbon_score': 85.5,
    'metrics': {
        'total_lines': 50,
        'nested_loops': 2,
        'complexity_score': 15
    },
    'issues': [
        CodeIssue(line=10, severity='medium', message='Nested loop detected')
    ]
}
```

**When to edit:**
- Adding new inefficiency patterns to detect
- Changing the carbon score calculation
- Adjusting severity levels
- Adding support for other programming languages

---

### `carbon_api.py` (162 lines)

**What it does:**
Fetches carbon intensity data from external APIs or generates demo data as a fallback.

**How it works:**
1. Tries to get data from ElectricityMap API (if you have an API key)
2. Falls back to WattTime API (if configured)
3. Uses simulated demo data if no APIs are configured
4. Caches results for 5 minutes to avoid excessive API calls

**What it provides:**
- Current carbon intensity for any region
- 24-72 hour forecasts
- Emissions calculations
- Regional comparisons

**Supported regions:**
- US: California, Texas, Mid-Atlantic, Pacific Northwest, New England
- Europe: Germany, France, UK, Denmark, Norway

**API response example:**
```python
{
    'region': 'US-CAL-CISO',
    'carbon_intensity': 250.0,  # gCO2eq/kWh
    'unit': 'gCO2eq/kWh',
    'timestamp': '2025-10-31T12:00:00',
    'renewable_percentage': 45.2
}
```

**When to edit:**
- Adding support for new APIs
- Changing cache duration (currently 5 minutes)
- Adding new regions
- Modifying demo data simulation

**Configuration:**
Set these environment variables for real APIs:
```bash
ELECTRICITY_MAPS_API_TOKEN=your_token
WATT_TIME_USER=your_username
WATT_TIME_PASSWORD=your_password
```

---

### `scheduler.py` (143 lines)

**What it does:**
Finds the best times to deploy your code based on when grid carbon intensity is lowest.

**How it works:**
1. Gets a forecast of carbon intensity for the next 24-72 hours
2. Creates time windows matching your deployment duration (e.g., 2 hours)
3. Calculates average carbon intensity for each window
4. Ranks windows from lowest to highest carbon
5. Shows you the top 5 best times to deploy

**Example scenario:**
```
Your deployment needs: 2 hours
Current time: 2 PM, carbon intensity = 400 gCO2eq/kWh
Best window: 6 AM tomorrow, carbon intensity = 180 gCO2eq/kWh
Savings: 55% reduction in carbon emissions!
```

**Workload types and multipliers:**
- **General**: 1x (baseline)
- **ML Training**: 5x (very compute-intensive)
- **Batch Processing**: 2x (moderate compute)
- **CI/CD**: 0.5x (quick, lightweight)
- **Data Processing**: 3x (intensive)

**When to edit:**
- Adding new workload types
- Changing recommendation algorithm
- Modifying time window logic
- Adding multi-region optimization

**Key algorithm:**
```python
for each hour in forecast:
    create window of [duration] hours
    calculate average carbon intensity
    rank all windows
return top 5 lowest-carbon windows
```

---

## Configuration Files

### `.streamlit/config.toml`

**What it does:**
Configures Streamlit server settings.

**Current settings:**
```toml
[server]
headless = true        # Run without opening browser automatically
address = "0.0.0.0"   # Listen on all network interfaces
port = 5000           # Use port 5000 (required for Replit)
```

**When to edit:**
- Changing port number
- Adjusting server behavior
- Enabling/disabling features
- Adding theme customization

**Don't change unless:**
You're deploying to a platform with different port requirements.

---

## Documentation Files

### `README.md`

**What it contains:**
- Project overview
- Quick start instructions
- Feature list
- Basic usage guide
- Technology stack
- Contributing guidelines

**Who should read it:**
Everyone! This is the first file people see.

### `QUICKSTART.md`

**What it contains:**
- 5-minute setup guide
- First steps walkthrough
- Troubleshooting tips
- Quick examples

**Who should read it:**
New users who want to get started fast.

### `DEPLOYMENT.md`

**What it contains:**
- Deployment instructions for multiple platforms
- Docker setup
- Cloud deployment (AWS, GCP, Azure, Heroku)
- Traditional server setup
- Environment configuration

**Who should read it:**
Anyone deploying to production or their own server.

### `ARCHITECTURE.md`

**What it contains:**
- Detailed technical documentation
- System architecture diagrams
- Component explanations
- Data flow diagrams
- Design patterns used
- Performance considerations

**Who should read it:**
Developers who want to understand or modify the codebase.

### `API_SETUP.md`

**What it contains:**
- Step-by-step API key setup
- ElectricityMap configuration
- WattTime configuration
- Troubleshooting API issues
- Best practices

**Who should read it:**
Users who want to connect real carbon intensity APIs.

### `FILE_GUIDE.md` (this file)

**What it contains:**
- Simple explanations of every file
- What each file does
- When to edit each file

**Who should read it:**
Anyone new to the project who wants to understand the structure.

### `replit.md`

**What it contains:**
- Project memory and documentation
- Recent changes log
- User preferences
- System architecture notes
- Feature roadmap

**Who should read it:**
Developers working on the project, especially when resuming work.

---

## Other Important Files

### `requirements.txt`

**What it does:**
Lists all Python packages needed to run GreenCompute.

**Contents:**
```
streamlit>=1.0.0           # Web framework
plotly>=5.0.0             # Charts and graphs
pandas>=2.0.0             # Data manipulation
numpy>=1.24.0             # Numerical computing
requests>=2.31.0          # HTTP requests
scikit-learn>=1.3.0       # Machine learning
folium>=0.15.0            # Maps
streamlit-folium>=0.15.0  # Map integration
```

**How to use:**
```bash
pip install -r requirements.txt
```

**When to edit:**
- Adding new Python packages
- Updating package versions
- Removing unused dependencies

**⚠️ On Replit:**
Don't edit manually! Use the package manager UI instead.

---

### `.gitignore` (recommended to create)

**What it does:**
Tells Git which files NOT to track.

**Recommended content:**
```
# Environment and secrets
.env
*.env
.env.local

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Streamlit
.streamlit/secrets.toml
```

**Why it's important:**
Prevents accidentally committing API keys or sensitive data.

---

## File Relationships

### How files work together:

```
app.py
  ├─ imports ─→ code_analyzer.py
  │               └─ analyzes code
  │               └─ returns issues + score
  │
  ├─ imports ─→ carbon_api.py
  │               ├─ fetches carbon data
  │               ├─ caches responses
  │               └─ returns intensity + forecasts
  │
  └─ imports ─→ scheduler.py
                  ├─ uses carbon_api
                  ├─ finds optimal windows
                  └─ returns recommendations
```

### Data flow example:

1. **User uploads code** → `app.py` receives it
2. **app.py** calls → `code_analyzer.analyze_code()`
3. **code_analyzer** returns → issues + carbon score
4. **app.py** displays → results to user
5. **app.py** saves → to analysis_history

---

## Common Tasks & Which Files to Edit

### Task: Change how code is scored

**Edit:** `code_analyzer.py`
- Modify `_calculate_carbon_score()` method
- Adjust penalty values

### Task: Add a new region

**Edit:** `carbon_api.py`
- Add region to `demo_regions` dictionary
- Update `get_available_regions()` method

### Task: Change UI colors/style

**Edit:** `app.py`
- Modify CSS in the `st.markdown()` section (lines 15-38)
- Update Plotly chart colors

### Task: Add a new page

**Edit:** `app.py`
- Add page name to sidebar radio button
- Add new `elif page == "New Page":` section
- Create page content

### Task: Change cache duration

**Edit:** `carbon_api.py`
- Modify `self.cache_duration = 300` (currently 5 minutes)

### Task: Adjust deployment recommendations

**Edit:** `scheduler.py`
- Modify `_generate_recommendation()` method
- Change workload factors dictionary

---

## File Size Reference

| File | Lines | Main Purpose | Complexity |
|------|-------|--------------|-----------|
| `app.py` | 602 | UI & orchestration | Medium |
| `code_analyzer.py` | 176 | Code analysis | Medium |
| `carbon_api.py` | 162 | Data fetching | Low |
| `scheduler.py` | 143 | Optimization | Medium |

**Total application code:** ~1,083 lines

---

## Quick Reference

### Need to...

**Change the UI?**
→ Edit `app.py`

**Detect new code patterns?**
→ Edit `code_analyzer.py`

**Add API support?**
→ Edit `carbon_api.py`

**Change scheduling logic?**
→ Edit `scheduler.py`

**Deploy the app?**
→ See `DEPLOYMENT.md`

**Set up APIs?**
→ See `API_SETUP.md`

**Understand architecture?**
→ See `ARCHITECTURE.md`

**Get started quickly?**
→ See `QUICKSTART.md`

---

## Summary

**Minimum files needed to run:**
```
app.py              # Main application
code_analyzer.py    # Code analysis
carbon_api.py       # Carbon data
scheduler.py        # Scheduling logic
requirements.txt    # Dependencies
.streamlit/config.toml  # Configuration
```

**Everything else is documentation to help you:**
- Understand the project
- Deploy it
- Configure it
- Extend it
- Maintain it

---

**Questions about a specific file?** See the detailed documentation in `ARCHITECTURE.md` or open an issue on GitHub!
