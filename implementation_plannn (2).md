# Implementation Plan - AI-Powered Healthcare FP&A Platform

A production-grade, interview-ready **AI-Powered Healthcare Financial Planning, Business Performance & Revenue Forecasting Platform** using real HCA Healthcare financial and operating data. The platform combines automated API/scraper-based data acquisition, SQL window functions, healthcare KPI analysis, driver-based forecasting, ARIMA with baseline validation, Monte Carlo scenario simulation, measurable business recommendations, LLM executive-report generation, a RAG assistant with numerical guardrails, and client-ready PDF/Excel/presentation deliverables.

---

## 0. Agent Handoff Context

### Why This Project Exists

This project is being built as a flagship portfolio project for a **FischerJordan Analyst/Data Analyst campus-recruitment process**. FischerJordan combines strategy, analytics, and technology and expects analysts to frame business problems, obtain and validate data, use Python/SQL and financial models, conduct quantitative and qualitative analysis, build predictive models, communicate recommendations, and measure business impact.

The implementation agent must optimize for an **Analyst/consulting interview**, not turn the project into a general Software Engineering portfolio application. Business clarity, data validity, model defensibility, financial reasoning, and client communication are more important than adding unnecessary infrastructure.

### Candidate and Interview Context

- Target role: Analyst/Data Analyst, not the separate FischerJordan SWE role.
- Primary interview value: demonstrate an end-to-end consulting workflow from ambiguous business question to measurable recommendation.
- The candidate must be able to explain every method, assumption, metric, query, model, and limitation included in the repository.
- The final application should be reproducible on a laptop and demo-ready in under five minutes.
- The project must use public, non-confidential data and must never imply access to HCA internal systems, budgets, patient records, or personally identifiable health information.

### JD Skill-to-Project Mapping

| FischerJordan JD expectation | How this project must demonstrate it |
| :--- | :--- |
| Identify business needs and frame a solution | Clear healthcare FP&A problem statement, stakeholder questions, assumptions, and decision outputs |
| Python and SQL analysis/modelling | Reproducible Python modules plus normalized SQL tables, joins, CTEs, and window functions |
| Workflow systems | One-command pipeline covering extract, validate, load, analyse, forecast, and report |
| Screen scrapers and APIs | HCA results scraper plus FRED API client with caching and source metadata |
| Identify and combine information sources | Source registry, data dictionary, provenance columns, reconciliation, and validation rules |
| Quantitative analysis | KPI, variance, driver, forecast, anomaly, sensitivity, and Monte Carlo analysis |
| Qualitative analysis | Structured review of annual reports, filings, management commentary, publications, and industry risks |
| Predictive modelling | Baseline-tested admissions, revenue, expense, and EBITDA forecasts |
| LLMs and generative AI | Executive-report generation plus a citation-grounded RAG assistant |
| Actionable recommendations | Problem-to-recommendation framework with quantified, explicitly estimated impact |
| Measure results | Scenario impact, forecast accuracy, recommendation KPI, and implementation-tracking design |
| Excel/financial models | Formula-driven assumptions, guidance, actuals, variances, forecasts, and scenarios workbook |
| Client presentations | One-page board PDF and a concise 5-7 slide consulting case deck |
| Attention to detail | Automated data, SQL, model, guardrail, and export tests |
| Multiple concurrent workstreams | Clearly separated data, analytics, forecasting, AI/reporting, and communication tracks |

### Required, Later, and Excluded Scope

#### Required for the Interview-Ready Version

1. HCA quarterly-result scraping and FRED API ingestion.
2. Automated, logged data pipeline with cached raw snapshots.
3. DuckDB/SQLite analytical model and tested SQL queries.
4. Healthcare KPIs, guidance variance, driver decomposition, and anomaly flags.
5. Baseline-tested forecasting and Monte Carlo scenarios.
6. Recommendation and measurable-impact tracker.
7. Qualitative research and citation-grounded RAG.
8. LLM executive report generation with numerical guardrails.
9. Streamlit dashboard, formula-driven Excel model, one-page PDF, and client presentation.
10. Git version control, automated tests, and a lightweight GitHub Actions workflow.

#### Add Only After the Required Version Works

- Docker packaging and public/cloud deployment.
- FastAPI endpoints for KPIs and forecasts.
- Google Sheets synchronization.

#### Explicitly Excluded From the Core Project

- React, Next.js, React Native, Figma, WebGL, or animation work.
- Node.js/Django microservices, GraphQL, gRPC, or event-driven architecture.
- Complex cloud infrastructure or enterprise observability platforms.
- Patient-level churn modelling without a valid public dataset.
- Claims of real realised savings when only scenario estimates are available.

### Implementation Principles for Any Agent

1. **Do not fabricate data.** Every historical value requires a source URL, period, unit, extraction date, and validation status.
2. **Keep actuals, guidance, statistical forecasts, and scenarios separate.**
3. **Report generation and RAG are different modules.** RAG retrieves evidence; verified Python/SQL calculations provide numbers; the LLM creates narrative; the report exporter formats the result.
4. **Prefer interpretable models and baselines.** A complex model that cannot beat a seasonal-naive baseline must not be presented as superior.
5. **Prevent leakage.** All forecast evaluation must use chronological or rolling-origin validation.
6. **Label estimated impact.** Scenario-based savings or gains are estimates, not realised business results.
7. **Build in dependency order.** Data and validation first, then SQL/KPIs, forecasting, scenarios, recommendations, AI, and finally presentation polish.
8. **Do not hide failures.** Missing data, failed validation, weak forecasts, and unsupported RAG questions must produce clear warnings.

---

## 1. Business Problem

Healthcare executives need to understand how patient volumes, pricing, staffing costs, supply costs, and facility utilization affect revenue and profitability. This project will:

- Consolidate HCA Healthcare financial and operational data into a single analytical database.
- Measure quarterly and annual business performance.
- Compare management guidance with actual results.
- Identify revenue, cost, margin, and utilization drivers.
- Forecast revenue, operating expenses, admissions, and Adjusted EBITDA.
- Simulate healthcare-specific best, base, and worst-case scenarios.
- Quantify the estimated financial impact of proposed actions.
- Combine quantitative results with qualitative management and industry evidence.
- Generate evidence-grounded executive explanations, recommendations, and client-ready reports.
- Automate the complete collection-to-report workflow.

> **Important terminology:** HCA does not publish its internal budgets. The public-data analysis will therefore use **Guidance vs Actual**, not claim to use internal Budget vs Actual. A separate user-defined planning table may be used for clearly labelled scenario budgets.

---

## 2. Sector, Company & Data Scope

| Item | Selection |
| :--- | :--- |
| **Sector** | Healthcare Services |
| **Company** | HCA Healthcare |
| **Historical period** | 2016 Q1 to 2025 Q4 |
| **Time-series size** | Approximately 40 quarterly observations |
| **Primary analysis level** | Consolidated company-quarter |
| **Optional extension** | Same-facility metrics and healthcare macroeconomic drivers |

### Official Data Sources

1. [HCA Healthcare Quarterly Results](https://investor.hcahealthcare.com/financials/quarterly-results/default.aspx)
   - Revenue, expenses, net income, Adjusted EBITDA, cash flow, capital expenditure, admissions, equivalent admissions, surgeries, revenue per admission, beds, and occupancy.
2. [HCA Healthcare Annual Reports](https://investor.hcahealthcare.com/financials/annual-reports/default.aspx)
   - Annual financial statements, operating discussion, risk factors, business drivers, and management commentary for the RAG knowledge base.
3. [HCA Healthcare SEC Filings](https://investor.hcahealthcare.com/financials/sec-filings/default.aspx)
   - Official 10-K and 10-Q filings for validation and document-grounded answers.
4. [FRED Hospital Services CPI](https://fred.stlouisfed.org/series/CWSR0000SEMD) - optional
   - Monthly healthcare price inflation aggregated into quarterly averages.

### Data Acquisition Method

- Use `requests` and `BeautifulSoup` to extract HCA quarterly-result tables and relevant earnings-release metadata.
- Use the FRED API for selected macroeconomic series; store the series identifier and retrieval timestamp.
- Save immutable raw HTML/JSON/CSV snapshots before transformation so every processed value is reproducible.
- Add retry, timeout, HTTP-status, schema-change, and missing-table handling.
- Respect source terms and use a descriptive user agent where required.
- Provide a checked-in processed sample so the demo works if a live source is temporarily unavailable.

### Source Registry

Create `data/source_registry.csv` with:

```text
source_id
source_name
source_type
source_url
reporting_period
retrieved_at
local_snapshot_path
content_hash
parser_version
validation_status
notes
```

### Minimum Required Dataset

#### `quarterly_financials.csv`

```text
quarter
revenue_million
salaries_benefits_million
supplies_expense_million
other_operating_expense_million
depreciation_million
interest_expense_million
net_income_million
adjusted_ebitda_million
operating_cash_flow_million
capital_expenditure_million
cash_million
total_debt_million
total_assets_million
```

#### `quarterly_operations.csv`

```text
quarter
number_of_hospitals
licensed_beds
beds_in_service
admissions
equivalent_admissions
emergency_room_visits
inpatient_surgeries
outpatient_surgeries
revenue_per_equivalent_admission
inpatient_revenue_per_admission
occupancy_rate
```

#### `annual_guidance.csv`

```text
year
revenue_guidance_low
revenue_guidance_high
revenue_guidance_midpoint
ebitda_guidance_low
ebitda_guidance_high
ebitda_guidance_midpoint
net_income_guidance_low
net_income_guidance_high
capex_guidance_low
capex_guidance_high
```

#### `macro_factors.csv` - optional

```text
quarter
hospital_services_cpi
healthcare_wage_index
unemployment_rate
```

---

## 3. Core KPIs

### Financial KPIs

- Revenue growth: QoQ and YoY
- Salaries and benefits as a percentage of revenue
- Supplies expense as a percentage of revenue
- Other operating expenses as a percentage of revenue
- Adjusted EBITDA and Adjusted EBITDA margin
- Net income and net margin
- Operating cash-flow margin
- Capital expenditure as a percentage of revenue
- Guidance midpoint vs actual variance

### Healthcare Operating KPIs

- Admissions growth
- Equivalent admissions growth
- Emergency-room visit growth
- Inpatient and outpatient surgery growth
- Revenue per equivalent admission
- Inpatient revenue per admission
- Occupancy rate
- Revenue per licensed bed
- EBITDA per equivalent admission

### Forecasting & Risk KPIs

- RMSE, MAE, and MAPE
- Forecast bias
- Prediction-interval coverage
- Best/base/worst-case revenue and EBITDA
- Probability of missing guidance

Do not include department-level profitability, doctor utilization, patient retention, or patient-level churn unless a valid supporting dataset is added. Do not fabricate unavailable operational figures.

---

## 4. Eight-Phase Execution Roadmap

| Phase | Module / Target | Description & Deliverables |
| :--- | :--- | :--- |
| **Phase 0** | **Setup, Automated Data Acquisition & Documentation** | Select HCA Healthcare and collect quarterly results from 2016 Q1 to 2025 Q4. Implement the HCA table scraper and optional FRED API client with timeouts, retries, caching, raw snapshots, source registry, and schema-change warnings. Build the financial, operational, guidance, and macro CSVs. Download annual reports and selected 10-K/10-Q filings for the knowledge base. Record source URL, reporting period, units, extraction date, parser version, and validation status. Set up Git, repository structure, `requirements.txt`, data dictionary, and README problem statement. |
| **Phase 1** | **Automated Workflow, Data Model, SQL & Quality Engine** | Implement `run_pipeline.py` to execute extract → snapshot → validate → transform → load → analyse → forecast → report with step-level logs and failure isolation. Load normalized `company`, `quarterly_financials`, `quarterly_operations`, `annual_guidance`, and optional `macro_factors` tables into DuckDB or SQLite. Use joins, CTEs, `LAG()`, `OVER()`, rolling averages, YoY/QoQ growth, and guidance-variance queries. Add duplicate, missing-value, unit, reconciliation, range, and source-provenance checks. Flag expense or KPI anomalies using transparent rules and Z-scores. |
| **Phase 2** | **Healthcare Executive KPI Dashboard** | Build Streamlit KPI cards and Plotly charts for revenue, expenses, EBITDA, margins, admissions, surgeries, occupancy, and revenue per admission. Include quarterly/annual toggles, time filters, actual-vs-guidance views, and financial-to-operational driver decomposition. |
| **Phase 3** | **Driver-Based & Time-Series Forecasting** | Forecast revenue, operating expenses, equivalent admissions, and Adjusted EBITDA. Use the relationship `Revenue = Equivalent Admissions × Revenue per Equivalent Admission` as the interpretable driver-based model. Compare seasonal-naive and moving-average baselines with exponential smoothing and ARIMA. Use chronological and rolling-origin validation; report MAE, RMSE, MAPE, forecast bias, and 80%/95% intervals. Keep model complexity appropriate for roughly 40 quarterly observations. |
| **Phase 4** | **What-If & Monte Carlo Simulation** | Add healthcare-specific controls for admissions growth, revenue per admission, salary inflation, supply-cost inflation, occupancy, and operating-expense ratios. Run at least 1,000 stochastic revenue and EBITDA trajectories. Present best/base/worst scenarios using clearly defined percentiles such as P10, P50, and P90, and calculate the probability of missing management guidance. Document distribution assumptions and limitations. |
| **Phase 5** | **Qualitative Research, LLM Executive Report, RAG & Guardrails** | Index annual reports, filings, earnings releases, management commentary, and selected healthcare publications using explicit chunk metadata, embeddings, and ChromaDB or FAISS. Build a citation-grounded RAG assistant for performance drivers, risks, guidance, and qualitative industry context. Separately generate a CFO-style executive report from verified Python/SQL metrics plus retrieved evidence. Validate every numerical claim, reject unsupported numbers, distinguish facts from projections, and preserve citations in the final narrative. |
| **Phase 6** | **Recommendations, Impact Measurement & Client Deliverables** | Implement a recommendation tracker using problem → evidence → recommendation → expected impact → implementation KPI → owner/status. Quantify estimated impact through the scenario engine and label it as estimated. Create a multi-tab Excel workbook containing assumptions, guidance, actuals, variances, KPIs, forecasts, scenarios, and recommendations. Export a one-page PDF board summary and prepare a 5-7 slide consulting case deck covering problem, approach, insights, forecast/scenarios, recommendations, impact, and limitations. |
| **Phase 7** | **Verification, CI, Interview Polish & Portfolio Readiness** | Add automated tests, structured logging, a lightweight GitHub Actions test workflow, architecture and data-lineage diagrams, data dictionary, modelling assumptions, limitations, standout insights, and reproducible setup instructions. Prepare a two-minute project pitch, model-choice defence, recommendation defence, and interview Q&A sheet. Clearly state that the project uses public data and guidance rather than confidential budgets. Docker/FastAPI/Google Sheets remain post-MVP extensions. |

---

## 5. Guidance & Scenario Calculations

```text
guidance_midpoint = (guidance_low + guidance_high) / 2
guidance_variance = actual - guidance_midpoint
guidance_variance_pct = (actual - guidance_midpoint) / guidance_midpoint * 100
```

```text
revenue_driver_estimate =
    equivalent_admissions × revenue_per_equivalent_admission
```

```text
adjusted_ebitda_margin =
    adjusted_ebitda / revenue × 100
```

The dashboard must label historical actuals, management guidance, statistical forecasts, and user-defined scenarios separately.

### Consulting Recommendation & Impact Framework

Every recommendation must contain:

```text
recommendation_id
business_problem
supporting_metric
supporting_document_citation
root_cause_or_hypothesis
recommended_action
scenario_assumptions
estimated_revenue_impact
estimated_cost_impact
estimated_ebitda_impact
implementation_kpi
measurement_period
owner_or_function
status
confidence
limitations
```

Example:

| Business problem | Evidence | Recommendation | Estimated impact | Measurement KPI |
| :--- | :--- | :--- | :--- | :--- |
| Salary-cost ratio exceeds its historical range | Salary/revenue ratio, anomaly flag, and management commentary | Test staffing reallocation under explicit service-level constraints | Scenario-derived EBITDA change; label as estimated | Salary/revenue ratio plus occupancy and service-volume guardrails |

The project must not invent realised client results. It may demonstrate how results would be measured after implementation.

---

## 6. Detailed File Architecture

Workspace location: `c:\Users\prakhar raj\Desktop\DA_2\`

```text
c:\Users\prakhar raj\Desktop\DA_2\
├── data/
│   ├── raw/
│   │   ├── hca_quarterly_results_raw.csv
│   │   ├── hca_annual_guidance_raw.csv
│   │   ├── macro_factors_raw.csv
│   │   └── snapshots/
│   ├── processed/
│   │   ├── quarterly_financials.csv
│   │   ├── quarterly_operations.csv
│   │   ├── annual_guidance.csv
│   │   └── macro_factors.csv
│   ├── source_registry.csv
│   ├── documents/
│   │   ├── annual_reports/
│   │   ├── quarterly_filings/
│   │   └── earnings_releases/
│   └── healthcare_fpna.duckdb
├── reports/
│   ├── executive_board_summary.pdf
│   ├── healthcare_fpna_model.xlsx
│   ├── fischerjordan_healthcare_case_deck.pptx
│   └── recommendation_impact_tracker.xlsx
├── logs/
├── .github/
│   └── workflows/
│       └── tests.yml
├── tests/
│   ├── test_data_acquisition.py
│   ├── test_data_quality.py
│   ├── test_sql_metrics.py
│   ├── test_forecasting.py
│   ├── test_simulation.py
│   ├── test_rag_guardrails.py
│   └── test_exports.py
├── requirements.txt
├── data_dictionary.md
├── client_deck_outline.md
├── hca_results_scraper.py
├── fred_api_client.py
├── run_pipeline.py
├── data_collector.py
├── data_loader.py
├── sql_layer.py
├── healthcare_kpi_engine.py
├── forecasting_engine.py
├── simulation_engine.py
├── qualitative_research.py
├── rag_engine.py
├── llm_narrative_guard.py
├── recommendation_impact_engine.py
├── excel_fpna_model.py
├── pdf_board_exporter.py
├── logging_config.py
├── app.py
└── README.md
```

### Suggested Dependencies

```text
pandas
numpy
duckdb
sqlalchemy
statsmodels
scikit-learn
plotly
streamlit
openpyxl
reportlab
pypdf
requests
beautifulsoup4
python-dotenv
chromadb
pytest
```

Use either ChromaDB or FAISS as the vector store; do not add both without a reason. Use the selected LLM and embedding SDK only after the non-AI analytical pipeline is working. Use Python's standard `logging` module unless a stronger requirement appears.

---

## 7. Verification Plan

### Automated Verification

Run `pytest` or a dedicated verification script to test:

1. Scraper/API success, cached fallback behaviour, raw snapshots, content hashes, and schema-change detection.
2. Data loading, schema, units, missing values, duplicates, and source metadata.
3. Financial-statement reconciliation and KPI formula accuracy.
4. SQL joins, CTEs, window functions, YoY/QoQ calculations, and guidance variance.
5. Forecast data leakage prevention, chronological splits, baseline comparison, and metric calculations.
6. Monte Carlo reproducibility with a fixed seed and correct percentile ordering.
7. Recommendation calculations and explicit estimated-impact labels.
8. RAG retrieval relevance, document citations, report generation, and numerical guardrail rejection.
9. Excel formulas and PDF/Excel export generation.
10. GitHub Actions execution of the core test suite.

### Manual Verification

1. Launch `streamlit run app.py`.
2. Test all filters, aggregation toggles, guidance comparisons, and operating-driver charts.
3. Change healthcare scenario inputs and verify revenue/EBITDA recomputation.
4. Verify that actuals, guidance, forecasts, and scenarios are visually distinguishable.
5. Ask the RAG assistant factual, numerical, and unsupported questions.
6. Confirm that unsupported answers are rejected and sourced answers cite the correct document.
7. Generate the executive report and confirm that RAG evidence and verified metrics are both present.
8. Inspect the Excel model, one-page PDF, impact tracker, and 5-7 slide client deck for readability and consistency.

### Definition of Done

The core project is complete only when:

- At least 2016 Q1-2025 Q4 HCA quarterly records are available with provenance and validation status.
- `python run_pipeline.py` can reproduce the processed database, KPIs, forecasts, recommendations, and reports from cached raw inputs.
- Live API/scraper failures fall back safely to cached snapshots without silently using stale or malformed data.
- SQL queries and financial/operating KPI calculations pass automated tests.
- Forecasts are evaluated against simple baselines with chronological validation and uncertainty intervals.
- Scenario outputs and recommendation impacts are clearly labelled as estimates.
- The LLM executive report contains only verified numerical claims.
- The RAG assistant returns document citations and refuses unsupported questions.
- The Streamlit dashboard, Excel model, board PDF, impact tracker, and client deck are demo-ready.
- The GitHub Actions test workflow passes.
- The README contains setup, architecture, data lineage, assumptions, limitations, screenshots, and the two-minute interview pitch.

---

## 8. Final Interview Positioning

### Resume Title

**AI-Powered Healthcare FP&A, Business Performance & Revenue Forecasting Platform**

### One-Line Resume Description

Built an end-to-end healthcare FP&A platform using ten years of HCA Healthcare quarterly financial and operating data, SQL driver analysis, validated revenue and EBITDA forecasting, Monte Carlo scenarios, and a citation-grounded LLM executive assistant with numerical guardrails.

### Two-Minute Story Structure

1. **Business problem:** Healthcare leaders need to understand how volumes, pricing, utilization, and costs drive profitability.
2. **Data:** Real HCA financial, operational, guidance, and filing data.
3. **Analysis:** SQL KPIs, guidance variance, expense anomalies, and driver decomposition.
4. **Forecasting:** Baselines, ARIMA, rolling validation, and uncertainty intervals.
5. **Decision support:** Healthcare-specific scenarios and probability of missing guidance.
6. **Recommendation and impact:** Evidence-linked actions with explicitly estimated financial impact and implementation KPIs.
7. **AI layer:** RAG-supported executive report generation with citations and numerical checks.
8. **Outcome:** A reproducible pipeline, dashboard, Excel FP&A model, board-ready PDF, impact tracker, and client presentation.

### Main Limitation

The project uses publicly available consolidated company data. It does not claim access to internal budgets, patient records, department-level profitability, or confidential operational systems.
