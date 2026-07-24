import sqlite3
import pandas as pd
from logging_config import logger

class SQLLayer:
    """
    Executes production analytical SQL queries using CTEs, Window Functions (LAG, OVER),
    YoY/QoQ Growth calculations, and Guidance Variance analysis.
    """
    def __init__(self, db_path: str = "data/healthcare_fpna.db"):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def get_quarterly_growth_and_margins_sql() -> pd.DataFrame:
        """
        SQL Query using CTEs and Window Functions (LAG OVER) to calculate:
        - QoQ Revenue Growth
        - YoY Revenue Growth (4-quarter LAG)
        - EBITDA Margin %
        - Net Margin %
        """
        query = """
        WITH FinancialMetrics AS (
            SELECT 
                quarter,
                year,
                revenue_million,
                salaries_benefits_million,
                supplies_expense_million,
                other_operating_expense_million,
                adjusted_ebitda_million,
                net_income_million,
                -- Window function for previous quarter revenue
                LAG(revenue_million, 1) OVER (ORDER BY quarter) AS prev_quarter_revenue,
                -- Window function for same quarter previous year revenue
                LAG(revenue_million, 4) OVER (ORDER BY quarter) AS prev_year_quarter_revenue,
                -- Window function for previous quarter EBITDA
                LAG(adjusted_ebitda_million, 1) OVER (ORDER BY quarter) AS prev_quarter_ebitda
            FROM quarterly_financials
        )
        SELECT 
            quarter,
            revenue_million,
            adjusted_ebitda_million,
            net_income_million,
            -- EBITDA Margin
            ROUND((adjusted_ebitda_million / revenue_million) * 100.0, 2) AS ebitda_margin_pct,
            -- Net Margin
            ROUND((net_income_million / revenue_million) * 100.0, 2) AS net_margin_pct,
            -- QoQ Growth %
            ROUND(((revenue_million - prev_quarter_revenue) / prev_quarter_revenue) * 100.0, 2) AS qoq_revenue_growth_pct,
            -- YoY Growth %
            ROUND(((revenue_million - prev_year_quarter_revenue) / prev_year_quarter_revenue) * 100.0, 2) AS yoy_revenue_growth_pct
        FROM FinancialMetrics
        ORDER BY quarter ASC;
        """
        conn = sqlite3.connect("data/healthcare_fpna.db")
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df

    def get_guidance_vs_actual_variance_sql() -> pd.DataFrame:
        """
        SQL Query joining Quarterly Financials with Annual Management Guidance
        to measure Guidance Midpoint vs Actual Performance Variance.
        """
        query = """
        WITH AnnualActuals AS (
            SELECT 
                year,
                SUM(revenue_million) AS total_actual_revenue,
                SUM(adjusted_ebitda_million) AS total_actual_ebitda,
                SUM(net_income_million) AS total_actual_net_income,
                SUM(capital_expenditure_million) AS total_actual_capex
            FROM quarterly_financials
            GROUP BY year
        )
        SELECT 
            a.year,
            a.total_actual_revenue,
            g.revenue_guidance_midpoint,
            ROUND(a.total_actual_revenue - g.revenue_guidance_midpoint, 2) AS revenue_guidance_variance_dollar,
            ROUND(((a.total_actual_revenue - g.revenue_guidance_midpoint) / g.revenue_guidance_midpoint) * 100.0, 2) AS revenue_guidance_variance_pct,
            
            a.total_actual_ebitda,
            g.ebitda_guidance_midpoint,
            ROUND(a.total_actual_ebitda - g.ebitda_guidance_midpoint, 2) AS ebitda_guidance_variance_dollar,
            ROUND(((a.total_actual_ebitda - g.ebitda_guidance_midpoint) / g.ebitda_guidance_midpoint) * 100.0, 2) AS ebitda_guidance_variance_pct,
            
            CASE 
                WHEN a.total_actual_revenue >= g.revenue_guidance_low AND a.total_actual_revenue <= g.revenue_guidance_high THEN 'MET GUIDANCE'
                WHEN a.total_actual_revenue > g.revenue_guidance_high THEN 'BEAT GUIDANCE'
                ELSE 'MISSED GUIDANCE'
            END AS guidance_status
        FROM AnnualActuals a
        JOIN annual_guidance g ON a.year = g.year
        ORDER BY a.year ASC;
        """
        conn = sqlite3.connect("data/healthcare_fpna.db")
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df

    def get_healthcare_operations_sql() -> pd.DataFrame:
        """
        SQL Query combining financial revenue with operating admissions to compute unit economics:
        - Revenue per Equivalent Admission
        - EBITDA per Equivalent Admission
        - Salaries % of Revenue
        - Occupancy Rate
        """
        query = """
        SELECT 
            f.quarter,
            f.revenue_million,
            f.adjusted_ebitda_million,
            f.salaries_benefits_million,
            ROUND((f.salaries_benefits_million / f.revenue_million) * 100.0, 2) AS salaries_pct_revenue,
            ROUND((f.supplies_expense_million / f.revenue_million) * 100.0, 2) AS supplies_pct_revenue,
            o.equivalent_admissions,
            o.admissions,
            o.occupancy_rate,
            ROUND((f.revenue_million * 1000000.0) / o.equivalent_admissions, 2) AS calc_rev_per_eq_admission,
            ROUND((f.adjusted_ebitda_million * 1000000.0) / o.equivalent_admissions, 2) AS ebitda_per_eq_admission
        FROM quarterly_financials f
        JOIN quarterly_operations o ON f.quarter = o.quarter
        ORDER BY f.quarter ASC;
        """
        conn = sqlite3.connect("data/healthcare_fpna.db")
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df

if __name__ == "__main__":
    sql_layer = SQLLayer()
    df_growth = SQLLayer.get_quarterly_growth_and_margins_sql()
    print("SQL Growth Sample:")
    print(df_growth.tail(5))
