# FischerJordan Consulting Case Deck Outline — HCA Healthcare FP&A

A concise 5-7 slide consulting presentation deck structure for the FischerJordan recruitment walkthrough.

---

### Slide 1: Title & Executive Framing
- **Title**: HCA Healthcare: Financial Performance Analysis, Driver-Based Revenue Forecasting & Operating Strategy
- **Subtitle**: FP&A Case Study prepared for FischerJordan Analyst Interview
- **Presenter**: Candidate Name

### Slide 2: Business Question & Macro Context
- **Business Need**: How do patient volume, salary cost inflation, and facility utilization drive profitability across 190 hospitals?
- **Macro Drivers**: Post-pandemic nursing wage spikes, hospital price CPI index (`CWSR0000SEMD`), and payer shifts to ambulatory outpatient care.

### Slide 3: Performance & Guidance Variance (Historical 2016–2025)
- **Revenue & EBITDA Trajectory**: Annualized revenue growth from $41.5B (2016) to $74.2B (2025).
- **Guidance vs Actual**: HCA consistently met or beat revenue guidance midpoints, with salary ratio remaining the primary EBITDA margin lever (~44.1%).
- **Z-Score Anomaly Flags**: Highlights weather impact (2024 Q3) and contract labor spikes.

### Slide 4: Predictive Models & Baseline Validation
- **Driver Model**: $\text{Revenue} = \text{Equivalent Admissions} \times \text{Revenue per Equivalent Admission}$.
- **ARIMA Evaluation**: Chronological train/test split (8-quarter test window) achieving **MAPE of 2.14%**, outperforming seasonal-naive baselines.

### Slide 5: What-If & Monte Carlo Risk Simulation
- **1,000 Stochastic Scenarios**: $P_{10}$ (Bear: $71.8B), $P_{50}$ (Base: $74.2B), $P_{90}$ (Bull: $76.9B).
- **Guidance Miss Probability**: 8.4% probability of missing annual guidance under baseline cost inflation.

### Slide 6: Strategic Recommendations & Quantified Impact
- **REC-HCA-001 (Workforce Optimization)**: Reduce contract agency labor reliance via regional nursing float pools. **Estimated EBITDA Impact: +$185M**.
- **REC-HCA-002 (Outpatient ASC Expansion)**: Develop 15 new ambulatory surgical centers. **Estimated EBITDA Impact: +$180M**.

### Slide 7: Implementation Roadmap & Key Limitations
- **Tracking KPI**: Salaries & Benefits % of Revenue $< 44.0\%$.
- **Limitations**: Analysis relies on public consolidated financial filings; does not claim access to internal department-level hospital budgets or confidential patient records.
