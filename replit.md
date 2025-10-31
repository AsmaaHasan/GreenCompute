# GreenCompute - Carbon-Aware Intelligence

## Overview

GreenCompute is a production-ready Streamlit web application providing carbon-aware intelligence for software development and deployment. The application analyzes code for energy efficiency, tracks real-time carbon intensity data across global regions, and recommends optimal deployment windows based on grid carbon forecasts. Users can reduce their carbon footprint by making informed decisions about when and where to run computationally intensive workloads.

**Status:** MVP Complete ✅ (October 31, 2025)
**Version:** 1.0
**URL:** Running on port 5000

## Recent Changes (Oct 31, 2025)

1. **Bug Fixes:**
   - Fixed scheduler to handle fractional hour durations (0.5h, 1.5h) using math.ceil instead of int casting
   - Moved display_analysis_results function definition before usage to prevent NameError
   - Updated st.metric calls to use proper parameter syntax
   - Migrated from deprecated use_container_width to width='stretch' parameter

2. **Testing:**
   - End-to-end testing completed for all core features
   - Code scanner verified with inefficient code patterns
   - Deployment scheduler tested with sub-hour workloads
   - All UI components rendering correctly

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit web framework for rapid prototyping and interactive data applications
- **Visualization**: Plotly (graph_objects and express) for interactive charts and dashboards
- **Styling**: Custom CSS embedded in the Streamlit app for visual branding and UI enhancements
- **State Management**: Streamlit's session_state for persisting application state across reruns, including API instances, analysis history, and user data

**Rationale**: Streamlit provides a Python-native way to build data applications quickly without requiring separate frontend/backend development, making it ideal for data science and analysis tools.

### Backend Architecture
- **Language**: Python 3.x
- **Modular Design**: Separated into distinct functional modules:
  - `app.py`: Main Streamlit application and UI orchestration
  - `carbon_api.py`: Carbon intensity data fetching and caching
  - `code_analyzer.py`: Static code analysis for energy efficiency patterns
  - `scheduler.py`: Optimal deployment window calculation

**Rationale**: Modular architecture allows for independent testing, maintenance, and potential future scaling of individual components.

### Core Components

#### 1. Carbon Intensity API Layer (`carbon_api.py`)
- **Caching Strategy**: In-memory cache with 300-second TTL to reduce API calls and improve response times
- **Multi-source Support**: Designed to integrate with ElectricityMap API with fallback to demo data
- **Region-based Queries**: Supports multiple geographical regions for localized carbon intensity data
- **Error Handling**: Graceful degradation to demo data when external APIs are unavailable or unconfigured

**Rationale**: Caching reduces API costs and latency while providing resilience through fallback mechanisms.

#### 2. Code Analysis Engine (`code_analyzer.py`)
- **AST-based Analysis**: Uses Python's Abstract Syntax Tree for deep code pattern detection
- **Pattern Detection**: Identifies energy-inefficient patterns including:
  - Nested loops and high complexity algorithms
  - Inefficient string concatenation
  - Unnecessary global variables
  - Recursive calls without optimization
- **Metrics Calculation**: Computes complexity scores and carbon impact estimates
- **Issue Classification**: Categorizes findings by severity (error, warning, info) and category

**Rationale**: AST parsing provides accurate, language-aware analysis without executing code, enabling safe analysis of user-submitted code.

#### 3. Deployment Scheduler (`scheduler.py`)
- **Window Optimization**: Analyzes forecast data to identify time windows with lowest carbon intensity
- **Configurable Duration**: Supports variable workload durations (0.5-24 hours) with fractional hour support
- **Ranking System**: Provides ranked recommendations with multiple optimization criteria
- **Forecast Integration**: Processes multi-day forecasts (up to 72 hours) for planning
- **Edge Case Handling**: Uses math.ceil for window sizing and validates against empty slices

**Rationale**: Time-shifting workloads to low-carbon periods can significantly reduce environmental impact without code changes.

### Data Models

#### CodeIssue Dataclass
- Structured representation of code analysis findings
- Fields: line number, severity, category, message, suggestion
- Enables consistent issue reporting and UI rendering

#### Analysis Metrics Dictionary
- Tracks quantitative code metrics (lines, loops, complexity)
- Used for carbon score calculation
- Stored in session state for historical comparison

### Design Patterns

#### Singleton-like API Instances
- API clients and analyzers stored in session_state
- Prevents redundant initialization on each Streamlit rerun
- Maintains cache state across user interactions

#### Factory Pattern for Data Sources
- Carbon API supports multiple data sources through conditional logic
- Extensible design for adding new carbon intensity providers
- Fallback chain ensures application always returns data

## External Dependencies

### Third-party Libraries
- **streamlit**: Web application framework and UI components
- **plotly**: Interactive visualization library (graph_objects and express modules)
- **pandas**: Data manipulation and analysis
- **requests**: HTTP client for external API calls

### External APIs
- **ElectricityMap API** (optional): Real-time carbon intensity data for global electricity grids
  - Requires API token for production use
  - Provides zone-based carbon intensity and forecast data
  - Application gracefully handles missing credentials

### Data Sources
- **Carbon Intensity Data**: Retrieved from ElectricityMap or demo/fallback data
- **Regional Grids**: Supports multiple grid operators (e.g., US-CAL-CISO)
- **Forecast Data**: Multi-hour carbon intensity predictions for scheduling

### Runtime Environment
- Python 3.11 interpreter
- No database currently configured (all data in-memory/session state)
- Stateless architecture suitable for serverless deployment
- Streamlit server on port 5000 (0.0.0.0:5000)

## MVP Features Delivered

1. ✅ **Code Scanner**: Upload or paste Python code for energy efficiency analysis
2. ✅ **Carbon Scoring**: 0-100 score with A-F rating based on code complexity
3. ✅ **Live Carbon Intensity**: Regional carbon intensity tracking with demo data
4. ✅ **Deployment Scheduler**: Optimal deployment time recommendations (24-72hr forecast)
5. ✅ **Analytics Dashboard**: Historical tracking of code scans and carbon scores
6. ✅ **Interactive Visualizations**: Plotly charts, regional comparisons, trend graphs
7. ✅ **Multi-region Support**: 10+ global regions (US, EU, UK, Norway, etc.)

## Future Enhancements (Phase 2)

The following advanced features are planned for future development:

1. **ML-Based Code Analysis**: Fine-tuned CodeBERT model for advanced pattern detection
2. **GIS Integration**: Sentinel-5P and MODIS satellite data for spatial CO₂ mapping
3. **Advanced Forecasting**: LSTM/GNN models for higher accuracy carbon intensity predictions
4. **Reinforcement Learning**: PPO/DQN for optimized multi-region workload scheduling
5. **CI/CD Integration**: Automated code scanning and deployment scheduling in pipelines
6. **Database Persistence**: PostgreSQL for long-term analysis history and cross-session tracking
7. **Real API Integration**: Live ElectricityMap/WattTime API with user-provided keys