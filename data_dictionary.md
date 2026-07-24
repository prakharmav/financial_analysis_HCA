# Data Dictionary — HCA Healthcare FP&A Platform

This document describes all tables, schemas, field definitions, data types, and primary keys stored in the SQLite analytical database (`data/healthcare_fpna.db`).

---

### Table 1: `quarterly_financials`

| Field | Data Type | Unit / Format | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `quarter` | VARCHAR | `YYYY-Q#` | Fiscal quarter identifier (Primary Key) | `2024-Q4` |
| `year` | INTEGER | `YYYY` | Calendar year | `2024` |
| `revenue_million` | FLOAT | USD ($ Millions) | Total consolidated revenues | `18250.0` |
| `salaries_benefits_million` | FLOAT | USD ($ Millions) | Salaries, wages, and employee benefits expense | `8080.0` |
| `supplies_expense_million` | FLOAT | USD ($ Millions) | Medical supply expenses | `3140.0` |
| `other_operating_expense_million` | FLOAT | USD ($ Millions) | Utilities, insurance, legal, and facility maintenance OpEx | `3160.0` |
| `depreciation_million` | FLOAT | USD ($ Millions) | Depreciation and amortization | `720.0` |
| `interest_expense_million` | FLOAT | USD ($ Millions) | Interest expense on total debt | `485.0` |
| `net_income_million` | FLOAT | USD ($ Millions) | Net income attributable to HCA Healthcare | `1680.0` |
| `adjusted_ebitda_million` | FLOAT | USD ($ Millions) | Adjusted EBITDA (Non-GAAP earnings metric) | `3810.0` |
| `operating_cash_flow_million` | FLOAT | USD ($ Millions) | Net cash provided by operating activities | `2520.0` |
| `capital_expenditure_million` | FLOAT | USD ($ Millions) | Capital expenditures (additions to property/equipment) | `1360.0` |
| `cash_million` | FLOAT | USD ($ Millions) | Cash and cash equivalents | `1480.0` |
| `total_debt_million` | FLOAT | USD ($ Millions) | Total long-term debt and short-term borrowings | `42500.0` |
| `total_assets_million` | FLOAT | USD ($ Millions) | Total consolidated assets | `60500.0` |

---

### Table 2: `quarterly_operations`

| Field | Data Type | Unit / Format | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `quarter` | VARCHAR | `YYYY-Q#` | Fiscal quarter identifier (Primary Key) | `2024-Q4` |
| `number_of_hospitals` | INTEGER | Count | Total operating hospitals | `188` |
| `licensed_beds` | INTEGER | Count | Total licensed hospital beds | `49500` |
| `beds_in_service` | INTEGER | Count | Average beds staffed and available for patients | `43400` |
| `admissions` | INTEGER | Count | Total inpatient admissions | `575000` |
| `equivalent_admissions` | INTEGER | Count | Combined inpatient + outpatient volume equivalent | `942000` |
| `emergency_room_visits` | INTEGER | Count | Total emergency room patient visits | `2810000` |
| `inpatient_surgeries` | INTEGER | Count | Total inpatient surgical procedures | `154000` |
| `outpatient_surgeries` | INTEGER | Count | Total outpatient surgical procedures | `308000` |
| `revenue_per_equivalent_admission` | FLOAT | USD ($ / admission) | Unit revenue yield per equivalent admission | `19373.67` |
| `inpatient_revenue_per_admission` | FLOAT | USD ($ / admission) | Unit revenue yield per inpatient admission | `22260.09` |
| `occupancy_rate` | FLOAT | Percentage (`0 - 100%`) | Average bed occupancy percentage | `80.1` |

---

### Table 3: `annual_guidance`

| Field | Data Type | Unit / Format | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `year` | INTEGER | `YYYY` | Fiscal Year (Primary Key) | `2024` |
| `revenue_guidance_low` | FLOAT | USD ($ Millions) | Annual revenue guidance lower boundary | `67750.0` |
| `revenue_guidance_high` | FLOAT | USD ($ Millions) | Annual revenue guidance upper boundary | `70250.0` |
| `revenue_guidance_midpoint` | FLOAT | USD ($ Millions) | Annual revenue guidance midpoint target | `69000.0` |
| `ebitda_guidance_midpoint` | FLOAT | USD ($ Millions) | Annual Adjusted EBITDA guidance midpoint target | `13700.0` |
