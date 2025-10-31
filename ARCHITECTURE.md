# GreenCompute - Technical Architecture

## Table of Contents

1. [System Overview](#system-overview)
2. [Application Architecture](#application-architecture)
3. [Component Details](#component-details)
4. [Data Flow](#data-flow)
5. [API Integration](#api-integration)
6. [File Reference](#file-reference)
7. [Design Patterns](#design-patterns)
8. [Performance Considerations](#performance-considerations)

---

## System Overview

GreenCompute is a carbon-aware software intelligence platform built using Streamlit, designed to help developers reduce the carbon footprint of their applications through code analysis and intelligent deployment scheduling.

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface                          │
│                  (Streamlit Frontend)                       │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐        │
│  │ Dash │  │ Code │  │Carbon│  │Deploy│  │Analyt│        │
│  │board │  │Scan  │  │ Mon. │  │Sched.│  │ ics  │        │
│  └──────┘  └──────┘  └──────┘  └──────┘  └──────┘        │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  Application Layer                          │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│  │ Code Analyzer  │  │  Carbon API    │  │  Scheduler   │ │
│  │   (AST-based)  │  │  (w/ caching)  │  │ (optimizer)  │ │
│  └────────────────┘  └────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                   Data Sources                              │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│  │ User Code      │  │ElectricityMap  │  │  Demo Data   │ │
│  │ (Python AST)   │  │   /WattTime    │  │  (fallback)  │ │
│  └────────────────┘  └────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## Application Architecture

### Technology Stack

- **Frontend Framework**: Streamlit 1.x
- **Language**: Python 3.11+
- **Code Analysis**: Python AST (Abstract Syntax Tree)
- **Data Visualization**: Plotly (interactive charts)
- **Data Processing**: Pandas, NumPy
- **HTTP Client**: Requests
- **State Management**: Streamlit session_state

### Application Structure

```
greencompute/
├── app.py                    # Main application & UI orchestration
├── code_analyzer.py          # Code analysis engine
├── carbon_api.py            # Carbon intensity API wrapper
├── scheduler.py             # Deployment scheduling logic
├── requirements.txt         # Python dependencies
├── .streamlit/
│   └── config.toml         # Streamlit server configuration
└── replit.md               # Project documentation
```

---

## Component Details

### 1. Main Application (`app.py`)

**Purpose**: Streamlit UI and application orchestration

**Key Responsibilities**:
- Multi-page navigation (Dashboard, Code Scanner, Monitor, Scheduler, Analytics)
- Session state management
- User input handling
- Data visualization
- Component initialization

**Architecture Patterns**:
- **Singleton Pattern**: API instances stored in `session_state`
- **Command Pattern**: User actions trigger specific analysis/API calls
- **Observer Pattern**: Streamlit's reactive model for UI updates

**Key Functions**:
```python
display_analysis_results(result, filename)
    # Renders code analysis results with metrics, issues, and recommendations
    # Parameters:
    #   - result: Dict containing carbon_score, metrics, and issues
    #   - filename: Name of analyzed file
```

**Session State Variables**:
- `carbon_api`: CarbonIntensityAPI instance
- `scheduler`: DeploymentScheduler instance
- `analyzer`: CodeAnalyzer instance
- `analysis_history`: List of past analysis results

---

### 2. Code Analyzer (`code_analyzer.py`)

**Purpose**: AST-based Python code analysis for energy efficiency

**Key Classes**:

#### `CodeIssue` (Dataclass)
```python
@dataclass
class CodeIssue:
    line: int              # Line number of issue
    severity: str          # 'high', 'medium', 'low'
    category: str          # Issue category (Performance, Memory, etc.)
    message: str           # Description of the issue
    suggestion: str        # Recommendation for improvement
```

#### `CodeAnalyzer` (Main Class)

**Detection Patterns**:

1. **Nested Loops**
   - Detects loops within loops (O(n²) complexity)
   - Flags depth ≥ 3 as high severity
   - Suggests vectorization or algorithmic optimization

2. **Recursive Functions**
   - Identifies functions that call themselves
   - Recommends memoization or iterative approaches

3. **String Concatenation**
   - Detects `+=` operations on strings in loops
   - Suggests `str.join()` or f-strings

4. **Global Variables**
   - Flags unnecessary global variable usage
   - Recommends function parameters or class attributes

5. **High Cyclomatic Complexity**
   - Measures control flow complexity
   - Flags functions with complexity > 10

**Carbon Score Calculation**:
```python
Base Score: 100

Penalties:
- Nested loops: -5 per occurrence
- Recursive calls: -3 per function
- String concatenations: -2 per occurrence
- Global variables: -1.5 per variable
- High severity issues: -8 per issue
- Medium severity issues: -4 per issue

Final Score = max(0, Base Score - Total Penalties)
```

**Efficiency Ratings**:
- 90-100: Grade A (Excellent)
- 75-89: Grade B (Good)
- 60-74: Grade C (Average)
- 40-59: Grade D (Below Average)
- 0-39: Grade F (Poor)

---

### 3. Carbon API (`carbon_api.py`)

**Purpose**: Fetch and cache carbon intensity data from multiple sources

**Key Class**: `CarbonIntensityAPI`

**Data Sources**:
1. **ElectricityMap API** (Primary, optional)
   - Requires: `ELECTRICITY_MAPS_API_TOKEN`
   - Endpoint: `https://api.electricitymap.org/v3/carbon-intensity/latest`
   - Data: Real-time carbon intensity in gCO2eq/kWh

2. **WattTime API** (Alternative, optional)
   - Requires: `WATT_TIME_USER`, `WATT_TIME_PASSWORD`
   - Data: Marginal emissions rate (MOER)

3. **Demo Data** (Fallback, always available)
   - Simulated regional data
   - Time-of-day variations
   - No external dependencies

**Caching Strategy**:
```python
Cache Key: f"{source}_{region}"
TTL: 300 seconds (5 minutes)
Eviction: Time-based
```

**Supported Regions**:
- US-CAL-CISO (California)
- US-MIDA-PJM (Mid-Atlantic)
- US-TEX-ERCO (Texas)
- US-NW-PACW (Pacific Northwest)
- US-NE-ISNE (New England)
- DE (Germany)
- FR (France)
- GB (United Kingdom)
- DK-DK1 (Denmark West)
- NO (Norway)

**Key Methods**:

```python
get_carbon_intensity(region: str, source: str) -> Dict
    # Fetches current carbon intensity for a region
    # Returns: {
    #   'region': str,
    #   'carbon_intensity': float,
    #   'unit': 'gCO2eq/kWh',
    #   'timestamp': ISO-8601 datetime,
    #   'renewable_percentage': float
    # }

get_forecast(region: str, hours: int) -> List[Dict]
    # Generates carbon intensity forecast
    # Returns list of hourly predictions

calculate_emissions(carbon_intensity, compute_hours, server_power_kw) -> Dict
    # Calculates CO2 emissions and equivalents
    # Returns: {
    #   'energy_kwh': float,
    #   'emissions_kg_co2': float,
    #   'trees_to_offset': float,
    #   'car_miles_equivalent': float
    # }
```

---

### 4. Deployment Scheduler (`scheduler.py`)

**Purpose**: Find optimal deployment windows with lowest carbon intensity

**Key Class**: `DeploymentScheduler`

**Algorithm**:
```python
1. Fetch forecast data for next 24-72 hours
2. Create sliding windows of specified duration
3. Calculate average and max intensity for each window
4. Rank windows by average carbon intensity
5. Return top recommendations with savings calculations
```

**Window Sizing**:
```python
# Handles fractional hours (0.5, 1.5, etc.)
window_size = max(1, math.ceil(duration_hours))

# Prevents empty windows and division-by-zero
if not window_data:
    continue
```

**Workload Types & Multipliers**:
- General: 1.0x
- ML Training: 5.0x (high compute)
- Batch Processing: 2.0x
- CI/CD: 0.5x (short-lived)
- Data Processing: 3.0x

**Key Methods**:

```python
find_optimal_windows(region, duration_hours, forecast_hours) -> List[Dict]
    # Finds all deployment windows and ranks them
    # Returns sorted list of windows with rankings

get_recommendations(region, workload_type, duration_hours) -> Dict
    # Provides actionable recommendations
    # Returns: {
    #   'status': 'success',
    #   'optimal_window': Dict,
    #   'top_5_windows': List[Dict],
    #   'potential_savings': {
    #       'percentage': float,
    #       'emissions_saved_kg': float
    #   },
    #   'recommendation': str
    # }

compare_regions(regions, duration_hours) -> List[Dict]
    # Compares optimal windows across multiple regions
```

---

## Data Flow

### Code Analysis Flow

```
┌─────────────┐
│ User uploads│
│  or pastes  │
│    code     │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ CodeAnalyzer    │
│ .analyze_code() │
└──────┬──────────┘
       │
       ├─► Parse with AST
       │
       ├─► Detect patterns
       │   ├─ Nested loops
       │   ├─ Recursion
       │   ├─ String concat
       │   └─ Complexity
       │
       ├─► Calculate metrics
       │
       ├─► Calculate carbon score
       │
       ▼
┌─────────────────┐
│ Return results  │
│ {score, issues, │
│    metrics}     │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Display results │
│ + Save history  │
└─────────────────┘
```

### Carbon Intensity Query Flow

```
┌─────────────┐
│User selects │
│   region    │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│Check cache for  │
│ region + source │
└──────┬──────────┘
       │
       ├─► Cache hit (< 5 min)
       │   └─► Return cached data
       │
       └─► Cache miss or expired
           │
           ▼
       ┌─────────────────┐
       │Try ElectricityMap│
       │ (if API key set) │
       └──────┬───────────┘
              │
              ├─► Success
              │   └─► Cache & return
              │
              └─► Failed/No key
                  │
                  ▼
              ┌──────────────┐
              │Use demo data │
              │ (simulated)  │
              └──────┬───────┘
                     │
                     ▼
              ┌──────────────┐
              │Cache & return│
              └──────────────┘
```

### Deployment Scheduling Flow

```
┌─────────────────┐
│User configures  │
│region, duration,│
│ workload type   │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│Get forecast (48h)   │
│from CarbonAPI       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│Create sliding       │
│windows              │
│(duration-sized)     │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│Calculate avg/max    │
│intensity per window │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│Sort by avg          │
│intensity (ascending)│
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│Calculate savings    │
│vs. immediate deploy │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│Return top 5 windows │
│with recommendations │
└─────────────────────┘
```

---

## API Integration

### ElectricityMap Integration

**Authentication**:
```python
headers = {"auth-token": os.getenv("ELECTRICITY_MAPS_API_TOKEN")}
```

**Endpoint**:
```
GET https://api.electricitymap.org/v3/carbon-intensity/latest
Parameters: zone=US-CAL-CISO
```

**Response Format**:
```json
{
  "zone": "US-CAL-CISO",
  "carbonIntensity": 250,
  "datetime": "2025-10-31T12:00:00.000Z",
  "updatedAt": "2025-10-31T12:01:00.000Z",
  "emissionFactorType": "lifecycle",
  "fossilFreePercentage": 45.2
}
```

### WattTime Integration

**Authentication**:
```python
response = requests.get(
    'https://api2.watttime.org/v2/login',
    auth=HTTPBasicAuth(username, password)
)
token = response.json()['token']
```

**Response Format**:
```json
{
  "freq": "300",
  "ba": "CAISO_NORTH",
  "percent": "53",
  "moer": "850.74",
  "point_time": "2025-10-31T12:00:00.00Z"
}
```

---

## File Reference

### `app.py` (602 lines)

**Purpose**: Main Streamlit application

**Key Sections**:
- Lines 1-39: Imports and CSS styling
- Lines 41-51: Session state initialization
- Lines 53-114: Helper function (display_analysis_results)
- Lines 116-194: Dashboard page
- Lines 196-226: Code Scanner page
- Lines 228-330: Carbon Intensity Monitor page
- Lines 332-467: Deployment Scheduler page
- Lines 469-594: Analytics page
- Lines 596-602: Sidebar footer

**Dependencies**:
```python
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
from code_analyzer import CodeAnalyzer
from carbon_api import CarbonIntensityAPI
from scheduler import DeploymentScheduler
```

---

### `code_analyzer.py` (176 lines)

**Purpose**: AST-based code analysis engine

**Classes**:
- `CodeIssue` (dataclass): Represents a single code issue
- `CodeAnalyzer`: Main analysis engine

**Key Methods**:
- `analyze_code()`: Main entry point
- `_analyze_ast()`: Walks AST tree
- `_check_nested_loops()`: Detects loop nesting
- `_check_function()`: Analyzes function complexity
- `_is_recursive()`: Identifies recursive functions
- `_calculate_carbon_score()`: Computes final score

**Dependencies**:
```python
import ast
import re
from typing import Dict, List, Tuple
from dataclasses import dataclass
```

---

### `carbon_api.py` (162 lines)

**Purpose**: Carbon intensity data fetching and caching

**Class**: `CarbonIntensityAPI`

**Key Methods**:
- `get_carbon_intensity()`: Fetch current intensity
- `get_forecast()`: Generate hourly forecast
- `calculate_emissions()`: Compute CO2 emissions
- `get_available_regions()`: List supported regions
- `_get_electricitymap_data()`: External API call
- `_get_demo_data()`: Fallback simulation

**Cache Structure**:
```python
{
  'demo_US-CAL-CISO': (data_dict, timestamp),
  'electricitymap_FR': (data_dict, timestamp)
}
```

**Dependencies**:
```python
import requests
import time
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json
```

---

### `scheduler.py` (143 lines)

**Purpose**: Deployment window optimization

**Class**: `DeploymentScheduler`

**Key Methods**:
- `find_optimal_windows()`: Generate and rank windows
- `get_recommendations()`: User-facing recommendations
- `compare_regions()`: Multi-region analysis
- `_generate_recommendation()`: Natural language output

**Algorithm Complexity**:
- Time: O(n) where n = forecast_hours
- Space: O(n) for window storage

**Dependencies**:
```python
from typing import Dict, List
from datetime import datetime, timedelta
import math
from carbon_api import CarbonIntensityAPI
```

---

## Design Patterns

### 1. Singleton Pattern

**Usage**: Session state management

```python
if 'carbon_api' not in st.session_state:
    st.session_state.carbon_api = CarbonIntensityAPI()
```

**Benefits**:
- Single instance across app reruns
- Maintains cache state
- Reduces initialization overhead

### 2. Factory Pattern

**Usage**: Data source selection in CarbonAPI

```python
if source == "electricitymap":
    data = self._get_electricitymap_data(region)
elif source == "demo":
    data = self._get_demo_data(region)
```

**Benefits**:
- Easy to add new data sources
- Graceful fallback mechanism
- Centralized source management

### 3. Strategy Pattern

**Usage**: Workload type multipliers in scheduler

```python
workload_factors = {
    'general': 1.0,
    'ml_training': 5.0,
    'batch_processing': 2.0
}
```

**Benefits**:
- Flexible workload modeling
- Easy to add new workload types
- Clear separation of concerns

### 4. Observer Pattern

**Usage**: Streamlit's reactive model

```python
# Any state change triggers UI update
st.session_state.analysis_history.append(new_result)
# UI automatically reflects change
```

---

## Performance Considerations

### 1. Caching Strategy

**API Response Caching**:
- TTL: 300 seconds
- Storage: In-memory dict
- Eviction: Time-based

**Streamlit Caching** (potential enhancement):
```python
@st.cache_data(ttl=300)
def get_carbon_data(region):
    return carbon_api.get_carbon_intensity(region)
```

### 2. AST Analysis Optimization

- Single-pass tree walking
- Early termination for syntax errors
- Pattern matching without code execution

### 3. Memory Management

**Session State**:
- Limited history storage
- Periodic cleanup possible
- No database overhead

**Forecast Data**:
- Maximum 72 hours
- Sliding window approach
- Minimal memory footprint

### 4. Computational Complexity

| Operation | Time Complexity | Space Complexity |
|-----------|----------------|------------------|
| Code Analysis | O(n) | O(n) |
| Window Finding | O(n) | O(n) |
| Carbon Forecast | O(n) | O(n) |
| UI Rendering | O(m) | O(m) |

Where:
- n = code lines or forecast hours
- m = UI components

---

## Security Considerations

### 1. Code Analysis Safety

- **No code execution**: AST parsing only
- **Syntax error handling**: Graceful degradation
- **Resource limits**: Streamlit's built-in limits

### 2. API Key Management

- **Environment variables**: Never hardcoded
- **Optional configuration**: App works without keys
- **No key exposure**: Server-side only

### 3. Input Validation

- **File upload**: Type checking (.py, .txt)
- **User input**: Sanitized by Streamlit
- **API responses**: Error handling and validation

---

## Future Enhancements

### Planned Architecture Changes

1. **Database Layer**
   - PostgreSQL for persistence
   - User accounts and multi-tenancy
   - Historical analysis storage

2. **ML Pipeline**
   - CodeBERT integration
   - LSTM forecasting models
   - Reinforcement learning scheduler

3. **Microservices**
   - Separate analyzer service
   - Independent scheduler service
   - API gateway

4. **Real-time Updates**
   - WebSocket connections
   - Live carbon intensity streaming
   - Collaborative features

---

## Appendix

### Dependencies Reference

```
streamlit>=1.0.0
plotly>=5.0.0
pandas>=2.0.0
numpy>=1.24.0
requests>=2.31.0
scikit-learn>=1.3.0
folium>=0.15.0
streamlit-folium>=0.15.0
```

### Configuration Files

**.streamlit/config.toml**:
```toml
[server]
headless = true
address = "0.0.0.0"
port = 5000
```

---

**Last Updated**: October 31, 2025
**Version**: 1.0.0
**Maintainer**: GreenCompute Team
