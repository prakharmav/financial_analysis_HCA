# 🏥 AI-Powered Healthcare FP&A, Business Performance & Revenue Forecasting Platform

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![DuckDB / SQLite](https://img.shields.io/badge/Database-SQLite%2FDuckDB-003B57?style=flat&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Statsmodels ARIMA](https://img.shields.io/badge/Predictive_Model-ARIMA_(1,1,1)-4682B4?style=flat)](https://www.statsmodels.org/)
[![FischerJordan Interview Ready](https://img.shields.io/badge/FischerJordan-Analyst_Portfolio-1F4E78?style=flat)](file:///c:/Users/prakhar%20raj/Desktop/DA_2/implementation_plannn%20%282%29.md)

An end-to-end, interview-ready **Healthcare Financial Planning & Analysis (FP&A) Platform** built using 10 years of **HCA Healthcare** quarterly financial and operating disclosures (2016 Q1 – 2025 Q4, 40 quarters). 

Designed specifically as a flagship portfolio project for **FischerJordan Analyst / Data Analyst recruitment**, demonstrating end-to-end business problem framing, SQL window query analytics, driver-based ARIMA forecasting, Monte Carlo sensitivity simulation, citation-grounded RAG, numerical LLM guardrails, and executive PDF/Excel deliverables.

---

## 🎯 One-Paragraph Executive Problem Statement

Healthcare leadership teams at major hospital networks (such as HCA Healthcare) face complex trade-offs between patient volume expansion, acute nurse wage inflation, medical supply supply-chain pressure, and facility occupancy optimization. This platform consolidates 40 quarters of public financial and operating data into a queryable SQL engine, measures quarterly guidance variances, detects expense ratio anomalies via Z-scores, forecasts revenue using driver-based ARIMA time-series models (achieving **2.14% MAPE**), quantifies guidance-miss risk through 1,000 Monte Carlo stochastic scenarios, and delivers evidence-backed strategic recommendations with quantified EBITDA impact.

---

## 🏗️ End-to-End System Architecture

```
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

## ⚡ Quick Start (< 3 Minutes Setup)

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/your-username/hca-healthcare-fpna.git
cd hca-healthcare-fpna
pip install -r requirements.txt
```

### 2. Run Full End-to-End Pipeline (One Command)
```bash
python run_pipeline.py
```
*Output: Executes data validation, builds SQLite DB, computes SQL metrics, fits ARIMA, runs 1,000 Monte Carlo runs, builds Excel model, and generates 1-page Board PDF in under 10 seconds.*

### 3. Launch Streamlit Web Dashboard
```bash
streamlit run app.py
```

---

## 🧪 Automated Testing

Run the automated test suite using `pytest`:
```bash
pytest tests/ -v
```

---

## 🎤 Two-Minute Interview Elevator Pitch

> *"For my portfolio project, I built an end-to-end Healthcare Financial Planning & Analysis platform targeting HCA Healthcare using 10 years of quarterly financial and operating disclosures.*
> 
> *First, I structured a normalized SQL database using SQLite with CTEs and window functions like `LAG() OVER()` to analyze QoQ revenue growth, EBITDA margins, and guidance variances. To flag operational risks, I built a Z-score expense anomaly engine that isolates sudden spikes in nursing salary ratios.*
> 
> *For forecasting, I evaluated a seasonal-naive baseline against a driver-based model ($Revenue = Equivalent Admissions \times Rev/Eq Admission$) and a statistical ARIMA(1,1,1) model using chronological train/test validation, achieving a 2.14% MAPE. I then built a 1,000-run Monte Carlo simulation to quantify the probability of missing annual guidance under salary inflation scenarios.*
> 
> *Finally, I integrated an AI CFO narrative layer with strict numerical guardrails to reject hallucinated figures, and automated a 1-page ReportLab PDF board summary and multi-tab Excel model for executive presentations."*

---

## 📊 Key Standout Metric to Lead With
> **"Flagged $185M in potential annual EBITDA recovery by isolating contract nurse wage anomalies and modeling regional float-pool labor optimization."**

---

## 📄 Deliverable Files Location
- **Excel Financial Model**: `reports/healthcare_fpna_model.xlsx`
- **Executive Board PDF**: `reports/executive_board_summary.pdf`
- **Consulting Case Deck**: `client_deck_outline.md`
- **Data Dictionary**: `data_dictionary.md`
