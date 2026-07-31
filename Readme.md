# B100 Intelligence

B100 Intelligence is a financial intelligence dashboard built with Streamlit and Plotly for analyzing company performance, market trends, risk exposure, and investment opportunities from processed CSV datasets.

## Project Overview

This project is designed as a production-style financial analytics platform for:
- market overview analysis
- company-level exploration
- rankings and scoring
- risk analysis
- investment opportunity evaluation
- AI financial analyst interface shell

The dashboard reads cleaned and processed output files from the `outputs/` folder and visualizes them through a Streamlit web app.

## Tech Stack

- Python
- Streamlit
- Plotly
- Pandas
- NumPy
- CSV-based data pipeline

## Folder Structure

```text
B100 Intelligence/
├── dashboard/
│   ├── app.py
│   ├── components/
│   │   ├── cards.py
│   │   ├── charts.py
│   │   └── sidebar.py
│   ├── pages/
│   └── utils/
│       ├── helpers.py
│       └── load_data.py
├── Dataset/
│   ├── processed/
│   └── row/
├── models/
├── notebooks/
├── outputs/
│   ├── company_insights.csv
│   ├── company_segments.csv
│   ├── executive_summary.csv
│   ├── investment_opportunities.csv
│   ├── master_dataset.csv
│   ├── profitability_rankings.csv
│   ├── risk_analysis.csv
│   ├── risk_companies.csv
│   └── top_growth_companies.csv
├── requirements.txt
├── test.py
├── README.md
└── .venv/
```

## How the Project Works

### 1. Data Sources
The project depends on processed output CSVs stored in the `outputs/` folder.

These files are loaded by the utilities in:
- `dashboard/utils/load_data.py`

Examples:
- `master_dataset.csv` → main company scorecard dataset
- `company_segments.csv` → segment classification data
- `risk_analysis.csv` → risk category and risk drivers
- `investment_opportunities.csv` → opportunity ranking data
- `profitability_rankings.csv` → profitability-based ranking
- `top_growth_companies.csv` → growth-based company ranking

### 2. Dashboard Flow
The main entry point is:
- `dashboard/app.py`

This file sets the page configuration, loads the required data, renders the dashboard theme, and routes between sections such as:
- Market Overview
- Company Explorer
- Ranking
- Risk Analysis
- AI Financial Analyst

### 3. Component Layer
Reusable UI and chart logic is separated into:
- `dashboard/components/cards.py` → KPI cards
- `dashboard/components/charts.py` → Plotly visualizations
- `dashboard/components/sidebar.py` → navigation and selection controls

### 4. Utility Layer
The data-loading layer is handled in:
- `dashboard/utils/load_data.py`

This file contains cached loaders for each dataset and keeps the app modular and efficient.

## How to Run the Website

### Option 1: Use the project virtual environment directly
From the project root:

```powershell
cd "E:\B100 Intelligence"
& "E:\venvs\b100-intelligence\Scripts\python.exe" -m streamlit run dashboard/app.py
```

### Option 2: Activate the environment first in PowerShell
```powershell
cd "E:\B100 Intelligence"
& "E:\venvs\b100-intelligence\Scripts\Activate.ps1"
streamlit run dashboard/app.py
```

### Option 3: Run with a specific port
```powershell
cd "E:\B100 Intelligence"
& "E:\venvs\b100-intelligence\Scripts\python.exe" -m streamlit run dashboard/app.py --server.port 8501
```

Then open the browser URL shown by Streamlit, typically:
- http://localhost:8501

## Important Notes

- The dashboard uses the real CSV outputs from the `outputs/` folder.
- Do not create fake or dummy data.
- Do not modify the ML pipeline or notebook logic unless required by a formal requirement change.
- The app is intentionally modular and built to preserve the existing project structure.
- The project is UI-first and uses Streamlit only for the frontend experience.

## Data-to-UI Connection Flow

```text
CSV Files in outputs/
        ↓
load_data.py
        ↓
app.py
        ↓
components/charts.py and cards.py
        ↓
Streamlit frontend UI
```

In simple terms:
- raw processed outputs are stored in `outputs/`
- `load_data.py` reads and prepares them
- `app.py` decides which dashboard section to render
- `charts.py` generates the visualizations
- `cards.py` builds the KPI display
- Streamlit shows everything in the browser

## Production Usage Notes

For a local or staging deployment:
1. Keep the `outputs/` files updated.
2. Ensure the correct Python environment is active.
3. Run the app using the project environment rather than a system Python.
4. Do not remove the `dashboard/` folder structure because it is the app architecture.

## Future Scope

- expand company analytics
- add deeper financial models
- add AI/LLM assisted insights
- connect to external data sources
- add authentication and deployment setup for production hosting

## Contact / Maintainer

This project is intended for internal financial intelligence workflows and dashboard monitoring.
