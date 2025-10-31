# GreenCompute - Carbon-Aware Software Intelligence

![Status](https://img.shields.io/badge/status-production-green)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11-blue)

## Overview

GreenCompute is a production-ready web application that helps software teams reduce their carbon footprint through intelligent code analysis and carbon-aware deployment scheduling. By analyzing code efficiency and tracking real-time grid carbon intensity, GreenCompute enables developers to make informed decisions about when and where to run computationally intensive workloads.

## Key Features

- **🔍 Code Energy Scanner**: Analyze Python code for energy-inefficient patterns using AST-based analysis
- **📊 Carbon Scoring**: Get 0-100 carbon scores with A-F efficiency ratings
- **🌍 Live Carbon Intensity Tracking**: Monitor real-time grid carbon intensity across 10+ global regions
- **⏰ Smart Deployment Scheduler**: Find optimal deployment windows to minimize carbon emissions
- **📈 Analytics Dashboard**: Track code quality improvements and carbon savings over time
- **🗺️ Multi-Region Support**: California, Texas, Germany, France, Norway, UK, and more

## Quick Start

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd greencompute
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app.py --server.port 5000
```

4. **Access the application**
Open your browser and navigate to `http://localhost:5000`

## Usage Guide

### Code Scanner

1. Navigate to **Code Scanner** in the sidebar
2. Choose between:
   - **Upload Code**: Upload a Python (.py) file
   - **Paste Code**: Paste code directly into the editor
3. Click **Analyze Code**
4. Review your Carbon Score, identified issues, and optimization suggestions

### Carbon Intensity Monitor

1. Navigate to **Carbon Intensity Monitor**
2. Select a region from the dropdown
3. View current carbon intensity and renewable energy percentage
4. Explore regional comparisons and calculate emissions for your workloads

### Deployment Scheduler

1. Navigate to **Deployment Scheduler**
2. Select your region and workload type
3. Set the expected duration (supports fractional hours like 0.5, 1.5, etc.)
4. Click **Get Recommendations**
5. View optimal deployment windows and potential carbon savings

### Analytics Dashboard

Track your progress over time with:
- Carbon score trends across multiple code scans
- Issue distribution across different files
- Historical analysis data

## Project Structure

```
greencompute/
├── app.py                  # Main Streamlit application
├── code_analyzer.py        # AST-based code analysis engine
├── carbon_api.py          # Carbon intensity API integration
├── scheduler.py           # Deployment scheduling logic
├── requirements.txt       # Python dependencies
├── .streamlit/
│   └── config.toml       # Streamlit configuration
├── README.md             # This file
├── DEPLOYMENT.md         # Deployment guide
├── ARCHITECTURE.md       # Technical architecture
└── replit.md            # Project documentation
```

## Configuration

### Streamlit Configuration

The application is pre-configured in `.streamlit/config.toml`:
- Server runs on `0.0.0.0:5000`
- Headless mode enabled for production

### API Integration (Optional)

For live carbon intensity data, you can configure:

**ElectricityMap API:**
1. Sign up at [electricitymaps.com](https://www.electricitymaps.com/)
2. Get your API token
3. Set environment variable: `ELECTRICITY_MAPS_API_TOKEN`

**WattTime API:**
1. Register at [watttime.org](https://www.watttime.org/)
2. Get your credentials
3. Set environment variables: `WATT_TIME_USER` and `WATT_TIME_PASSWORD`

Note: The application works fully with demo data if no API keys are configured.

## Technology Stack

- **Frontend Framework**: Streamlit 1.x
- **Visualization**: Plotly, Pandas
- **Code Analysis**: Python AST (Abstract Syntax Tree)
- **Data Processing**: NumPy, Pandas
- **HTTP Client**: Requests
- **ML Ready**: scikit-learn (for future enhancements)

## Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `ELECTRICITY_MAPS_API_TOKEN` | ElectricityMap API token | No | Uses demo data |
| `WATT_TIME_USER` | WattTime username | No | Uses demo data |
| `WATT_TIME_PASSWORD` | WattTime password | No | Uses demo data |

## Development

### Running in Development Mode

```bash
streamlit run app.py --server.port 5000
```

### Testing

The application has been end-to-end tested for:
- Code analysis with various inefficient patterns
- Deployment scheduling with fractional hour durations
- All UI components and visualizations
- Multi-region carbon intensity tracking

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions for:
- Docker deployment
- Cloud platforms (AWS, GCP, Azure)
- Replit deployment
- Traditional server deployment

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed technical documentation including:
- System architecture
- Component design
- Data flow
- API integration patterns

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Roadmap

### Phase 2 (Future Enhancements)

- Fine-tuned CodeBERT ML model for advanced pattern detection
- GIS satellite data integration (Sentinel-5P, MODIS)
- LSTM/GNN models for carbon intensity forecasting
- Reinforcement learning for multi-region workload optimization
- CI/CD pipeline integration
- PostgreSQL database for persistent storage
- User authentication and multi-tenancy

## License

MIT License - see LICENSE file for details

## Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check existing documentation
- Review the ARCHITECTURE.md for technical details

## Acknowledgments

- Carbon intensity data methodology based on [Electricity Maps](https://www.electricitymaps.com/)
- Inspired by the [Green Software Foundation](https://greensoftware.foundation/)
- Code efficiency patterns from various performance optimization research

---

**Built with 💚 for a sustainable future**
