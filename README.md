# 🏥 AI-Powered Healthcare FP&A & Revenue Forecasting Platform

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![DuckDB / SQLite](https://img.shields.io/badge/Database-SQLite%2FDuckDB-003B57?style=flat&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Statsmodels ARIMA](https://img.shields.io/badge/Predictive_Model-ARIMA_(1,1,1)-4682B4?style=flat)](https://www.statsmodels.org/)
[![FischerJordan Interview Ready](https://img.shields.io/badge/FischerJordan-Analyst_Portfolio-1F4E78?style=flat)](#)

An end-to-end, interview-ready **Healthcare Financial Planning & Analysis (FP&A) Platform** built using 10 years of **HCA Healthcare** quarterly financial and operating disclosures (2016 Q1 – 2025 Q4, 40 quarters). 

This platform was designed as a comprehensive portfolio project demonstrating end-to-end business problem framing, SQL window query analytics, driver-based ARIMA forecasting, Monte Carlo sensitivity simulations, and executive PDF/Excel reporting.

---

## ✅ Problem Statement

Healthcare leadership teams at major hospital networks (like HCA) face complex trade-offs between patient volume expansion, acute nurse wage inflation, medical supply-chain pressure, and facility occupancy optimization. FP&A teams often struggle to rapidly synthesize decades of historical operating data to proactively identify expense anomalies or accurately forecast revenue amidst macroeconomic volatility. There is a critical need for an automated system that can query historical variances, detect margin deterioration in real-time, and statistically quantify the risk of missing annual corporate guidance.

---

## ✅ Solution Approach

The solution is a fully automated, modular Python pipeline that ingests raw SEC financial disclosures and normalizes them into a highly-performant local SQL database. By decoupling the analytical logic (SQL/Pandas) from the presentation layer (Streamlit), the system can independently execute complex statistical tasks—such as Z-score anomaly detection, time-series ARIMA forecasting, and Monte Carlo simulations. The final insights are then routed through an LLM Narrative Guard to generate hallucination-free executive commentary, ultimately outputting to interactive web dashboards, automated Excel models, and 1-page PDF Board Summaries.

---

## ✅ Tech Stack Selection

- **Core Language:** Python 3.10+
- **Frontend / UI:** Streamlit, Plotly (Interactive Data Visualization)
- **Data Engineering & SQL:** Pandas, NumPy, SQLite3 (CTE & Window Functions)
- **Machine Learning & Statistics:** `statsmodels` (ARIMA), SciPy (Z-score anomaly detection), Stochastic Monte Carlo Simulation
- **Generative AI / NLP:** RAG logic for querying public SEC filings and narrative generation with absolute numerical guardrails.
- **Reporting & Exports:** `reportlab` (PDF generation), `openpyxl` (Automated Excel Financial Modeling)
- **Testing:** `pytest` (End-to-End Pipeline Unit Testing)

---

## ✅ Workflow & Architecture

```text
 ┌─────────────────────────────────────────────────────────────────────────┐
 │                       HCA Investor Disclosures & SEC Filings             │
 └────────────────────────────────────┬────────────────────────────────────┘
                                      │
     ┌────────────────────────────────┼────────────────────────────────┐
     │ Scraper & FRED API Ingestion   │ Local Immutable Snapshots      │
     └────────────────────────────────┴────────────────────────────────┘
                                      │
                         ┌────────────▼────────────┐
                         │ SQL Engine (SQLite/DB)  │
                         │ Window Functions & CTEs │
                         └────────────┬────────────┘
                                      │
   ┌──────────────────────────────────┼──────────────────────────────────┐
   │                                  │                                  │
┌──▼──────────────────────┐ ┌─────────▼────────────────┐ ┌──────────────▼───────────┐
│ Healthcare KPI &        │ │ Driver & ARIMA           │ │ 1,000 Monte Carlo        │
│ Z-Score Anomaly Engine  │ │ Forecasting (RMSE/MAPE)  │ │ Simulation Engine ($P10/50/90)
└──────────┬──────────────┘ └─────────┬────────────────┘ └──────────────┬───────────┘
           │                          │                                 │
           └──────────────────────────┼─────────────────────────────────┘
                                      │
                        ┌─────────────▼─────────────┐
                        │ AI CFO Narrative Layer    │
                        │ Numerical Guardrail Check │
                        └─────────────┬─────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        │                             │                             │
┌───────▼──────────────┐   ┌──────────▼─────────────┐    ┌──────────▼──────────────┐
│ Streamlit Interactive│   │ Multi-Tab Excel Model  │    │ 1-Page PDF Board Deck   │
│ Dashboard (App)      │   │ (openpyxl Formulas)    │    │ Summary (ReportLab)     │
└──────────────────────┘   └────────────────────────┘    └─────────────────────────┘
```

---

## ✅ Implementation Details

This project is modularized into specialized computational engines to simulate a real-world enterprise FP&A pipeline:

1. **SQL Layer (`sql_layer.py`)**: Acts as the analytical foundation. Uses DuckDB/SQLite to execute complex Window Functions (e.g., `LAG() OVER()`) to calculate Year-over-Year (YoY) growth, margins, and guidance variances directly at the database level.
2. **Exploratory Data Analysis (`eda_analysis.py`)**: Analyzes 40 quarters of data to uncover strong seasonality (Q4 peaks in revenue/admissions), high volume-to-revenue correlation (r=0.94), and tracks historical margin baselines.
3. **Healthcare KPI & Anomaly Engine (`healthcare_kpi_engine.py`)**: Computes executive-level metrics and employs a Z-score algorithm to isolate historical periods where expense ratios (like nursing salaries) spiked abnormally compared to rolling averages.
4. **Forecasting Engine (`forecasting_engine.py`)**: Fits both a statistical **ARIMA(1,1,1)** time-series model and a fundamental Driver-Based model against a seasonal-naive baseline to project 8-quarter forward revenues.
5. **Simulation Engine (`simulation_engine.py`)**: Runs a 1,000-iteration Monte Carlo simulation, randomizing admission growth and expense inflation within probability distributions to calculate the exact % risk of missing annual corporate guidance (P10/P50/P90 scenarios).
6. **AI CFO & Narrative Guard (`llm_narrative_guard.py`)**: Generates automated executive commentary summarizing the financial results. It includes a strict numerical verification layer that cross-references LLM-generated numbers against actual SQL/Pandas outputs to absolutely prevent hallucinations.
7. **Exporter Modules (`pdf_board_exporter.py`, `excel_fpna_model.py`)**: Programmatically generate a pixel-perfect 1-page PDF Board Deck and a multi-tab, formula-driven Excel Financial Model for external stakeholders.

---

## ✅ Future Scope

- **Real-Time API Integration:** Connect directly to the FRED (Federal Reserve Economic Data) API to dynamically pull in macroeconomic indicators (like interest rates and national nursing wage inflation metrics) to use as exogenous variables in an `ARIMAX` model.
- **Facility-Level Granularity:** Expand the SQLite schema to track revenue and EBITDA margins down to the individual regional hospital facility level, enabling geospatial performance mapping.
- **Automated Airflow Orchestration:** Wrap the `run_pipeline.py` script into an Apache Airflow DAG to automate weekly financial ingestion, testing, and report generation on a scheduled cron job.
- **LLM Agentic Workflows:** Upgrade the AI CFO layer into an autonomous agent that can natively execute SQL queries based on natural language prompts from executives (e.g., *"What was our margin in Q2 2020?"*).

---

## ⚡ Quick Start (< 3 Minutes Setup)

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/prakharmav/financial_analysis_HCA.git
cd financial_analysis_HCA
pip install -r requirements.txt
```

### 2. Run Full End-to-End Pipeline (One Command)
```bash
python run_pipeline.py
```

### 3. Launch Streamlit Web Dashboard
```bash
streamlit run app.py
```

---

## 📂 Project Structure
```text
├── data/
│   ├── processed/          # Final CSVs used by Streamlit & Engines
│   ├── raw/                # Immutable scraped HTML/CSV snapshots
│   └── source_registry.csv # Metadata tracking source URLs and timestamps
├── reports/                # Generated Excel models and PDF Board Decks
├── tests/                  # Pytest unit tests for all engines
├── app.py                  # Main Streamlit Dashboard UI
├── eda_analysis.py         # Advanced statistical profiling and correlation
├── forecasting_engine.py   # ARIMA and Driver-based modeling
├── healthcare_kpi_engine.py# P&L Metrics and Z-score anomaly detection
├── sql_layer.py            # SQLite Window Functions & CTE queries
├── simulation_engine.py    # Monte Carlo simulation logic
├── run_pipeline.py         # 1-click execution script
└── requirements.txt        # Python package dependencies
```
