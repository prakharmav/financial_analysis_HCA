# 🏥 AI-Powered Healthcare FP&A & Revenue Forecasting Platform

**Author:** Prakhar Raj  
**GitHub:** [https://github.com/prakharmav](https://github.com/prakharmav) | **License:** MIT License  

---

## 1. Project Title
**HCA Healthcare FP&A Financial Performance Analysis & Revenue Forecasting Platform**

## 2. One-Line Project Objective
An end-to-end Healthcare Financial Planning & Analysis (FP&A) platform that ingests 10 years of public disclosures (40 quarterly observations) to decompose revenue growth, analyze cost driver anomalies, evaluate a multi-model forecasting tournament with 4-fold expanding rolling validation, and simulate EBITDA guidance risk using dynamic historical ratios and Monte Carlo methods.

## 3. Business Problem
Healthcare executives and FP&A teams must constantly balance patient volume expansion, acute nurse wage inflation, medical supply-chain pressures, and facility occupancy optimization. Operating in a high-fixed-cost environment means small shifts in nurse wages or patient admissions create severe EBITDA margin volatility. Leadership requires automated tools to synthesize quarterly financial releases, detect expense anomalies, decompose revenue growth into volume vs pricing effects, and quantify the probability of missing annual management guidance under macroeconomic stress.

## 4. Target Users
- **CFOs & Finance Leadership**: For guidance risk quantification, board summary reports, and scenario stress-testing.
- **FP&A & Corporate Strategy Teams**: For volume-price growth decomposition, dynamic ratio forecasting, and cost anomaly detection.
- **Healthcare Data & Business Analysts**: For reproducible time-series benchmarking, SQL analytical layer querying, and interactive Streamlit reporting.

## 5. Official Data Sources
- **Primary Financial Disclosures**: HCA Healthcare Inc. (NYSE: HCA) Quarterly Earnings Releases, SEC Form 10-K (Annual Reports), SEC Form 10-Q (Quarterly Reports), and HCA Investor Relations financial data tables.
- **Macroeconomic Data (Optional)**: Federal Reserve Bank of St. Louis (FRED API) for Hospital Services CPI (`CPIHOSNS`) and Healthcare Employment Cost Indexes.
- **Integrity Guarantee**: All financial data is 100% public, non-confidential, and reconciled against official SEC filings.

## 6. Date Range and Dataset Size
- **Historical Period**: 2016-Q1 through 2025-Q4 (10 full years)
- **Dataset Size**: 40 quarterly consolidated company-level observations
- **Granularity**: Company-wide consolidated quarterly financials and operational statistics

## 7. Dataset Fields
- `quarter`: Calendar quarter string (YYYY-QN)
- `revenue_million`: Consolidated quarterly revenue ($ Millions)
- `salaries_benefits_million`: Salaries, wages, and employee benefits expenses ($ Millions)
- `supplies_million`: Medical supplies and pharmaceutical expenses ($ Millions)
- `other_opex_million`: Other operating expenses ($ Millions)
- `ebitda_million`: Adjusted EBITDA ($ Millions)
- `net_income_million`: Net income attributable to HCA Healthcare ($ Millions)
- `admissions`: Inpatient hospital admissions count
- `equivalent_admissions`: Total equivalent admissions (inpatient + outpatient ratio adjusted)
- `calc_rev_per_eq_admission`: Revenue per equivalent admission ($)
- `occupancy_rate`: Licensed hospital bed occupancy rate (%)

## 8. Technology Stack
- **Programming & Core**: Python 3.10+, Pandas, NumPy
- **Database & Query Layer**: SQLite, DuckDB, SQLAlchemy, SQL (Window Functions & CTEs)
- **Time-Series Forecasting**: Statsmodels (ARIMA, SARIMA, Exponential Smoothing), Scikit-learn
- **Simulation & Analytics**: NumPy Random, SciPy Statistics
- **Dashboard & Visualization**: Streamlit 1.30+, Plotly Express & Graph Objects
- **Reporting & Deliverables**: OpenPyXL (Excel models), ReportLab (PDF Board Decks), HTML5/CSS3/JS
- **Testing & Verification**: Pytest 8.0+

## 9. Project Architecture
```
[SEC Filings / IR Scraper] ──> [Raw Data Registry (CSV/JSON)]
                                       │
                                       ▼
                     [Data Quality & Reconciliation Engine]
                                       │
                                       ▼
                    [Normalized SQLite DB (data/healthcare_fpna.db)]
                                       │
           ┌───────────────────────────┼───────────────────────────┐
           ▼                           ▼                           ▼
[SQL & KPI Layer]             [Forecasting Engine]        [Simulation Engine]
  • Window Functions (LAG)      • 4-Fold Rolling CV         • Dynamic TTM Ratios
  • Growth & Margin CTEs        • Baselines (Naive/Seas)    • 4 EBITDA Scenarios
  • Z-score Anomalies           • ETS / ARIMA / SARIMA      • 2D Sensitivity Heatmap
  • Vol-Price Decomposition     • Residual Diagnostics      • 1,000 Monte Carlo Runs
           │                           │                           │
           └───────────────────────────┼───────────────────────────┘
                                       ▼
                       [Streamlit UI & Export Engine]
                         • 8 Interactive Dashboard Tabs
                         • Automated Multi-Tab Excel Model
                         • 1-Page Executive PDF Board Deck
                         • Standalone Master Interview Guide
```

## 10. Repository Structure
- `app.py`: Streamlit multi-tab interactive dashboard (8 tabs).
- `forecasting_engine.py`: Multi-model time-series forecasting engine with 4-fold expanding rolling CV and Ljung-Box residual diagnostics.
- `simulation_engine.py`: Dynamic TTM ratio calculation, EBITDA scenario engine, 2D sensitivity matrix, and 1,000-run Monte Carlo simulation.
- `sql_layer.py`: SQLite analytical query layer with SQL Window Functions (`LAG`) and CTEs.
- `eda_analysis.py`: Exploratory Data Analysis engine with Volume-Price growth decomposition.
- `healthcare_kpi_engine.py`: KPI computation engine.
- `llm_narrative_guard.py`: AI CFO executive narrative builder with numerical claim guardrails.
- `rag_engine.py`: Disclosure grounded query engine.
- `recommendation_impact_engine.py`: FischerJordan strategic recommendation matrix builder.
- `excel_export_engine.py`: Multi-tab formula-driven Excel model generator (`reports/healthcare_fpna_model.xlsx`).
- `pdf_export_engine.py`: Executive PDF board deck generator (`reports/executive_board_summary.pdf`).
- `run_pipeline.py`: Master pipeline runner executing end-to-end ETL, forecasting, simulation, and report builds.
- `data/`: Raw CSVs, processed financial tables, and SQLite database.
- `reports/`: Output deliverables (Excel models, PDF board decks, `interview_guide.html`).
- `tests/`: Automated pytest unit test suite (20 tests covering data quality, forecasting, simulation, and SQL queries).

## 11. Data Pipeline Workflow
1. **Extraction**: Automated scraping of HCA Investor Relations tables backed up by validated historical cache.
2. **Validation & Reconciliation**: Verification of row counts, date formats, non-negative bounds, and EBITDA statement math reconciliations.
3. **Storage & Normalization**: SQLite database construction with relational analytical tables.
4. **Analytics & SQL Extraction**: Execution of Window Function SQL queries for QoQ/YoY growth and Z-score outlier detection.
5. **Forecasting**: 4-fold expanding-window cross-validation across 6 models with residual health diagnostics.
6. **Simulation**: Dynamic TTM ratio extraction, scenario grid generation, and 1,000-run Monte Carlo simulation.
7. **Reporting**: Generation of Streamlit UI, multi-tab Excel financial model, Executive PDF deck, and standalone HTML Master Interview Guide.

## 12. KPI Definitions
- **QoQ Revenue Growth (%)**: $\frac{\text{Revenue}_t - \text{Revenue}_{t-1}}{\text{Revenue}_{t-1}} \times 100$
- **YoY Revenue Growth (%)**: $\frac{\text{Revenue}_t - \text{Revenue}_{t-4}}{\text{Revenue}_{t-4}} \times 100$
- **EBITDA Margin (%)**: $\frac{\text{Adjusted EBITDA}_t}{\text{Revenue}_t} \times 100$
- **Salary Ratio (%)**: $\frac{\text{Salaries \& Employee Benefits}_t}{\text{Revenue}_t} \times 100$
- **Supply Ratio (%)**: $\frac{\text{Supplies Expense}_t}{\text{Revenue}_t} \times 100$
- **Revenue per Equivalent Admission ($)**: $\frac{\text{Revenue}_t}{\text{Equivalent Admissions}_t}$

## 13. Revenue-Driver Formula and Decomposition
Using the revenue identity $\text{Revenue} = \text{Equivalent Admissions } (V) \times \text{Revenue per Equivalent Admission } (P)$, YoY revenue change ($\Delta R = R_1 - R_0$) is decomposed into:
- **Volume Effect ($M)**: $\Delta V \times P_0 = (V_1 - V_0) \times P_0 / 10^6$
- **Pricing/Mix Effect ($M)**: $\Delta P \times V_0 = (P_1 - P_0) \times V_0 / 10^6$
- **Interaction Effect ($M)**: $\Delta V \times \Delta P = (V_1 - V_0) \times (P_1 - P_0) / 10^6$
- **Empirical Result (2024–2025)**: YoY revenue growth was approximately 56% volume-driven and 44% pricing/mix-driven across recent quarters.

## 14. Forecasting Models Evaluated
1. **Regular Naive**: Baseline repeating last quarter's revenue.
2. **Seasonal Naive (Lag-4)**: Baseline repeating same quarter from previous year.
3. **ETS (Holt-Winters)**: Exponential smoothing with additive trend and quarterly seasonality.
4. **ARIMA(1,1,1)**: Autoregressive integrated moving average model.
5. **SARIMA(1,1,1)(1,1,1)₄**: Seasonal ARIMA explicitly modeling quarterly 4-period cycles.
6. **Driver-Based Benchmark**: Revenue identity forecast ($\text{Eq Admissions} \times \text{Rev/Eq Admission}$).

## 15. Baseline Formulas
- **Regular Naive Baseline**: $\hat{y}_{t+h} = y_t$
- **Seasonal Naive Baseline (Lag-4)**: $\hat{y}_{t+h} = y_{t+h-4}$

## 16. Four-Fold Expanding-Validation Design
- **Minimum Training Window**: 24 quarters (2016-Q1 to 2021-Q4)
- **Forecast Horizon ($h$)**: 4 quarters (1 full year ahead)
- **Fold Origins**:
  - Fold 1: Train on Q1–Q24 ──> Validate on Q25–Q28 (2022-Q1 to 2022-Q4)
  - Fold 2: Train on Q1–Q28 ──> Validate on Q29–Q32 (2023-Q1 to 2023-Q4)
  - Fold 3: Train on Q1–Q32 ──> Validate on Q33–Q36 (2024-Q1 to 2024-Q4)
  - Fold 4: Train on Q1–Q36 ──> Validate on Q37–Q40 (2025-Q1 to 2025-Q4)

## 17. Data-Leakage Prevention
- **Chronological Slicing**: Training data is strictly restricted to $t \le T_{\text{origin}}$ for each fold.
- **Independent Model Refitting**: Models are re-instantiated and re-fit from scratch on every fold.
- **No Global Preprocessing**: Differencing and transformations are computed solely inside training folds.
- **Division-by-Zero Safety**: Epsilon guard `y_true_safe = np.where(np.abs(y_true) < 1e-8, 1e-8, y_true)` prevents NaN/Inf distortion in MAPE calculations.

## 18. Error Metric Definitions
- **Mean Absolute Error (MAE)**: $\frac{1}{n} \sum_{t=1}^n |y_t - \hat{y}_t|$
- **Root Mean Squared Error (RMSE)**: $\sqrt{\frac{1}{n} \sum_{t=1}^n (y_t - \hat{y}_t)^2}$
- **Mean Absolute Percentage Error (MAPE)**: $\frac{100\%}{n} \sum_{t=1}^n \left| \frac{y_t - \hat{y}_t}{y_t} \right|$

## 19. Actual Model-Comparison Results (4-Fold Expanding Validation)
| Model | MAE Mean ($M) | RMSE Mean ($M) | MAPE Mean (%) | Successful Folds |
|-------|---------------|----------------|---------------|------------------|
| **SARIMA(1,1,1)(1,1,1)₄** | **$297.1M ± $111.9M** | **$351.6M ± $132.3M** | **1.79% ± 0.71%** | 4 / 4 |
| **ETS (Holt-Winters)** | $369.6M ± $277.8M | $415.2M ± $269.8M | 2.17% ± 1.56% | 4 / 4 |
| **Regular Naive** | $412.5M ± $201.3M | $553.3M ± $270.0M | 2.40% ± 1.21% | 4 / 4 |
| **ARIMA(1,1,1)** | $414.6M ± $239.8M | $555.3M ± $295.2M | 2.42% ± 1.44% | 4 / 4 |
| **Seasonal Naive (Lag-4)** | $998.1M ± $329.7M | $1040.8M ± $329.6M | 5.86% ± 1.81% | 4 / 4 |
| *Driver-Based Identity* | *$0.0M ± $0.0M* | *$0.0M ± $0.0M* | *0.00% ± 0.00%* | *4 / 4 (In-Sample Identity)* |

## 20. Winner-Selection Rule
The winning model is selected strictly based on **lowest out-of-sample MAPE Mean across all 4 expanding validation folds**. Among pure statistical time-series models, **SARIMA(1,1,1)(1,1,1)₄** wins with an out-of-sample MAPE of **1.79% ± 0.71%**, outperforming non-seasonal ARIMA (2.42%) and Regular Naive (2.40%).

## 21. Residual Diagnostics and Ljung-Box Interpretation
- **Model Evaluated**: SARIMA(1,1,1)(1,1,1)₄
- **Ljung-Box Test (Lag 4)**: $p$-value = **0.3135** ($p > 0.05$)
- **Interpretation**: We fail to reject the null hypothesis $H_0$. Residuals show no statistically significant autocorrelation at lag 4 and behave like white noise, confirming the model is well-specified.
- **Mean Forecast Bias**: +$66.92M over 32 evaluation residuals (slight positive under-prediction tendency).
- **Small-Sample Caveat**: Ljung-Box test power is naturally reduced on small quarterly samples ($N \approx 32$).

## 22. Dynamic Historical-Ratio Methodology
Instead of hardcoding expense ratios, the simulation engine calculates ratios dynamically from the **Trailing Twelve Months (TTM)** of historical actuals (2025-Q1 to 2025-Q4, total revenue ~$74.1B):
- **Salary Ratio**: 44.2% of revenue
- **Supply Ratio**: 17.2% of revenue
- **Other Opex Ratio**: 17.2% of revenue
- **Baseline EBITDA Margin**: 20.32%

## 23. EBITDA Scenario Formulas
- $\text{Simulated Revenue} = \text{Base Revenue} \times (1 + \text{Volume Growth}) \times (1 + \text{Pricing Growth})$
- $\text{Total Opex} = \text{Salary Base} \times (1 + \text{Wage Inf}) + \text{Supply Base} \times (1 + \text{Supply Inf}) + \text{Other Base} \times (1 + \text{Other Growth})$
- $\text{EBITDA} = \text{Simulated Revenue} - \text{Total Opex}$
- $\text{EBITDA Margin (\%)} = \frac{\text{EBITDA}}{\text{Simulated Revenue}} \times 100$

**Scenario Outcomes (Base Revenue = $74,100M):**
- **Base Case** (+2.0% Vol, +2.5% Price, +3.5% Wage, +3.0% Supply): Revenue = $77,471.5M | EBITDA = $17,396.7M | EBITDA Margin = 22.46%
- **Upside Case** (+5.0% Vol, +3.0% Price, +2.0% Wage, +2.0% Supply): Revenue = $80,144.7M | EBITDA = $20,588.9M | EBITDA Margin = 25.69% (+$3,192.2M vs Base)
- **Downside Case** (-2.0% Vol, +1.5% Price, +6.0% Wage, +5.0% Supply): Revenue = $73,718.4M | EBITDA = $12,377.8M | EBITDA Margin = 16.79% (-$5,019.0M vs Base)

## 24. Sensitivity-Matrix Methodology
Generates a 6×6 grid mapping **Wage Inflation (+1.0% to +8.5%)** vs **Patient Volume Growth (-4.0% to +6.0%)** to compute resulting EBITDA Margin (%), holding pricing growth at +2.5% and supply inflation at +3.0%. This reveals non-linear margin compression thresholds.

## 25. Monte Carlo Methodology
Runs 1,000 stochastic iterations sampling admissions growth, pricing growth, wage inflation, and supply inflation from normal distributions calibrated to 10-year historical standard deviations:
- **Revenue Distribution**: P10 (Bear) = $74,648M | P50 (Base) = $77,558M | P90 (Bull) = $80,839M
- **EBITDA Distribution**: P10 = $14,620M | P50 = $17,575M | P90 = $20,864M
- **Guidance Miss Risk**: 7.5% probability of falling below the annual revenue guidance midpoint.

## 26. Dashboard Features
Streamlit dashboard (`app.py`) featuring 8 interactive tabs:
1. 📊 **Executive KPI & Guidance**: Top metrics, YoY trends, and quarterly variance cards.
2. ⚠️ **Variance & Anomalies**: Cost ratio Z-score anomaly flags ($Z \ge 2.0$).
3. 📈 **Forecasting Tournament**: Expanding CV table, SARIMA ACF plot, residual bias chart, 8-Qtr forecast with 95% CI.
4. 🎲 **Scenarios & Sensitivity**: Dynamic ratio banner, Base/Upside/Downside table, custom sliders, 2D heatmap, Monte Carlo histogram.
5. 🤖 **AI CFO & RAG Assistant**: Guardrailed AI executive commentary and SEC disclosure RAG chatbot.
6. 💡 **Strategic Recommendations**: Quantified ROI recommendations matrix.
7. 🔍 **EDA Insights**: Correlation heatmap, seasonality bars, and Volume-Price stack chart.
8. ⚠️ **Limitations & Methodology**: Data limits, small-sample warnings, and model selection rationale.

## 27. Business Insights
- **Pricing vs Volume Growth**: Revenue growth in recent quarters was ~56% volume-driven and ~44% pricing/mix-driven.
- **Labor Sensitivity**: Salary expenses are HCA's largest cost center (44.2% of revenue). A +1% unhedged wage inflation spike reduces annual EBITDA by ~$340M.
- **Seasonality Pattern**: Q4 consistently generates highest quarterly revenue due to elective surgery volume before insurance deductibles reset.

## 28. Recommendations
1. **Contract Nursing Optimization**: Convert high-cost temporary agency hours into permanent staff, targeting a 150 bps salary ratio reduction ($~1,100M EBITDA impact).
2. **High-Margin Surgical Mix Shift**: Expand outpatient surgery center capacity to drive revenue per admission ($~650M EBITDA impact).

## 29. Assumptions
- Dynamic expense ratios reflect recent TTM cost structure.
- Inflation inputs sample from stationary normal distributions around historical means.
- Public consolidated figures reflect overall HCA corporate performance.

## 30. Limitations
- **Small Sample Size**: 40 quarterly records (2016-Q1 to 2025-Q4) limits deep learning (LSTM/XGBoost) applicability and reduces Ljung-Box test statistical power.
- **Public Consolidated Data Only**: No facility-level, service-line, or patient PHI data.
- **Guidance vs Estimate**: Analysis evaluates management guidance against analytical models, not internal facility budgets.
- **Correlation ≠ Causation**: Driver decomposition reflects mathematical identity attribution.

## 31. Installation and Execution Commands
```bash
# 1. Clone repository and install dependencies
git clone https://github.com/prakharmav/financial_analysis_HCA.git
cd financial_analysis_HCA
pip install -r requirements.txt

# 2. Run the end-to-end analytics pipeline (ETL -> DB -> Forecast -> Simulation -> Reports)
python run_pipeline.py

# 3. Launch the Streamlit interactive dashboard
streamlit run app.py
```

## 32. Testing Instructions
```bash
# Execute the complete automated unit testing suite (20 tests)
python -m pytest tests/ -v --tb=short
```

---

## Project Status
- ✅ **Data Scraping & Verification**: Fully functional with local cache fallback
- ✅ **SQL Layer & Window Functions**: Fully functional with SQLite DB (`data/healthcare_fpna.db`)
- ✅ **Forecasting Tournament & Rolling CV**: Fully functional (SARIMA 1.79% MAPE)
- ✅ **Scenario Analysis & Monte Carlo**: Fully functional with dynamic TTM ratios
- ✅ **Streamlit Dashboard & Automated PDF/Excel Exports**: Fully functional
- ✅ **Master Interview Guide**: Fully functional (`reports/interview_guide.html`)
