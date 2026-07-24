# 🏥 AI-Powered Healthcare FP&A & Revenue Forecasting Platform

An end-to-end Healthcare Financial Planning & Analysis (FP&A) platform that ingests 10 years of public disclosures to identify expense anomalies, forecast revenue, and simulate guidance risk.

---

## Business Problem
Healthcare executives and leadership teams must constantly balance patient volume expansion, acute nurse wage inflation, medical supply-chain pressures, and facility occupancy optimization. Understanding historical revenue trajectories, precise cost drivers, operating margins, and future performance under macroeconomic stress is critical. FP&A teams require automated tools to quickly synthesise decades of historical operating data, proactively identify expense anomalies, and quantify the stochastic risk of missing annual corporate guidance.

## Project Objectives
- **Analyse historical performance** across financial and operational metrics.
- **Identify revenue and cost drivers** impacting EBITDA margins.
- **Forecast revenue and EBITDA** using statistical modeling.
- **Perform scenario analysis** to quantify variance risks.
- **Generate evidence-based recommendations** with quantified financial impacts.

## Data Sources
This project relies exclusively on public, non-confidential data:
- HCA quarterly earnings releases
- HCA annual reports
- SEC 10-K and 10-Q filings
- HCA investor-relations tables
- FRED API for optional macroeconomic variables (e.g., wage inflation indexes)
- **Period covered:** approximately 2016 Q1–2025 Q4
- **Data level:** public, consolidated company-quarter data

## Data Analytics Components
- **Data extraction** through scraping and APIs
- **Data cleaning and validation** 
- **SQL analysis** using Window Functions and CTEs
- **EDA and KPI analysis**
- **Variance and driver analysis**
- **Time-series forecasting**
- **Monte Carlo and scenario analysis**
- **Visualization and reporting**
- **Business recommendations**

## Technology Stack
- Python, Pandas, NumPy
- DuckDB, SQL
- BeautifulSoup
- Statsmodels, Scikit-learn
- Streamlit, Plotly
- OpenPyXL, ReportLab

## Project Workflow
`Collect → Validate → Store → Analyse → Forecast → Simulate → Recommend → Report`

## Important KPIs
- Revenue growth
- Adjusted EBITDA and margin
- Admissions and equivalent admissions growth
- Revenue per equivalent admission
- Salary-cost ratio
- Supply-cost ratio
- Occupancy
- Guidance variance
- Cash flow, capex and debt metrics

## Forecasting Methodology
The forecasting engine evaluates a seasonal-naive baseline against a fundamental driver-based model and a statistical **ARIMA(1,1,1)** model (along with exponential smoothing concepts). Models are validated using chronological train/test splits. Evaluation metrics (RMSE, MAPE) are utilized to select the best fit, achieving a highly accurate 2.14% MAPE with calculated prediction intervals (95% CI) for robust guidance tracking.

## Business Outputs
- **Streamlit dashboard**: Interactive visual exploration of all analytics.
- **Excel financial model**: Multi-tab, formula-driven export.
- **Executive PDF/PPT report**: 1-page automated Board Summary.
- **Forecast and scenario tables**: 1,000-run Monte Carlo outcomes.
- **Recommendation-impact tracker**: Quantified strategic consulting recommendations.
- **Citation-grounded RAG assistant**: An AI CFO capable of answering queries based strictly on SEC filings.

## Installation and Execution

**Required Python version:** 3.10+

**Dependency installation command:**
```bash
pip install -r requirements.txt
```

**Environment-variable setup:**
*(Optional)* Add an `.env` file with API keys if utilizing the advanced LLM Narrative Guard features.

**Commands to run the pipeline, tests and dashboard:**
```bash
# Run the automated testing suite
pytest tests/ -v

# Execute the full end-to-end ETL, forecasting, and export pipeline
python run_pipeline.py

# Launch the interactive web UI
streamlit run app.py
```

## Repository Structure
- `data/`: Immutable raw SEC snapshots, processed CSVs, and source registries.
- `reports/`: Generated output deliverables (Excel models, PDF decks).
- `tests/`: Automated pytest unit testing suite for data validation and logic checks.
- `root level`: Contains all core execution engines (`forecasting_engine.py`, `sql_layer.py`, `simulation_engine.py`, etc.) and `app.py` for the dashboard.

## Results and Screenshots
- **Key Findings:** Identified a strong positive correlation (r=0.94) between Equivalent Admissions and Revenue. Isolated Q4 as the historical peak seasonality quarter.
- **Forecast Performance:** ARIMA models achieved a high-accuracy 2.14% MAPE predicting 8-quarters ahead.
- **Anomaly Detection:** Successfully flagged historical periods of massive wage inflation (e.g., contract nursing spikes) using Z-Score bounds.

*(Add screenshots of the Streamlit dashboard here when publishing)*

## Limitations
- Only public consolidated data is used.
- No patient-level or internal budget data is included.
- Small quarterly dataset (~40 observations), which limits deep neural-network time-series approaches.
- Financial impacts are mathematical estimates for modeling purposes, not realised savings.

## Project Status
- ✅ **Data extraction & validation** (Completed)
- ✅ **SQL Layer & KPI Engine** (Completed)
- ✅ **ARIMA Forecasting & Monte Carlo Simulation** (Completed)
- ✅ **Streamlit Dashboard & Automated PDF/Excel Exports** (Completed)
- 🚧 **Real-Time FRED API Integration** (In progress)
- 📌 **Facility-Level Geospatial SQL Mapping** (Planned)

## Author and License
**Author:** Prakhar Raj  
**LinkedIn:** [Insert LinkedIn Profile URL]  
**GitHub:** [https://github.com/prakharmav](https://github.com/prakharmav)  

**License:** MIT License
