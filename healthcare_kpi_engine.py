import pandas as pd
import numpy as np
from sql_layer import SQLLayer
from logging_config import logger

class HealthcareKPIEngine:
    """
    Computes Healthcare Financial KPIs, Guidance Variance Metrics, 
    and detects Z-score expense anomalies across historical periods.
    """
    def __init__(self, db_path: str = "data/healthcare_fpna.db"):
        self.sql_layer = SQLLayer(db_path)
        
    @staticmethod
    def compute_all_kpis() -> dict:
        """
        Calculates executive summary KPIs, latest quarter metrics, and full time-series metrics.
        """
        df_growth = SQLLayer.get_quarterly_growth_and_margins_sql()
        df_ops = SQLLayer.get_healthcare_operations_sql()
        df_guidance = SQLLayer.get_guidance_vs_actual_variance_sql()
        
        # Combined full dataframe
        df_combined = pd.merge(df_growth, df_ops[['quarter', 'equivalent_admissions', 'occupancy_rate', 'salaries_pct_revenue', 'supplies_pct_revenue', 'calc_rev_per_eq_admission', 'ebitda_per_eq_admission']], on='quarter')
        
        latest_q = df_combined.iloc[-1]
        prev_q = df_combined.iloc[-2]
        
        latest_metrics = {
            'latest_quarter': latest_q['quarter'],
            'revenue_million': latest_q['revenue_million'],
            'prev_revenue_million': prev_q['revenue_million'],
            'revenue_qoq_growth_pct': latest_q['qoq_revenue_growth_pct'],
            'revenue_yoy_growth_pct': latest_q['yoy_revenue_growth_pct'],
            'ebitda_million': latest_q['adjusted_ebitda_million'],
            'prev_ebitda_million': prev_q['adjusted_ebitda_million'],
            'ebitda_margin_pct': latest_q['ebitda_margin_pct'],
            'net_margin_pct': latest_q['net_margin_pct'],
            'salaries_pct_revenue': latest_q['salaries_pct_revenue'],
            'supplies_pct_revenue': latest_q['supplies_pct_revenue'],
            'occupancy_rate': latest_q['occupancy_rate'],
            'equivalent_admissions': latest_q['equivalent_admissions'],
            'rev_per_eq_admission': latest_q['calc_rev_per_eq_admission']
        }
        
        return {
            'latest': latest_metrics,
            'historical_df': df_combined,
            'guidance_df': df_guidance
        }

    @staticmethod
    def detect_expense_anomalies(df: pd.DataFrame, z_threshold: float = 2.0) -> pd.DataFrame:
        """
        Detects Z-score expense anomalies on Salaries & Supplies % of revenue.
        Formula: Z = (x - mean) / std_dev
        Flags periods where expense ratios spike > z_threshold standard deviations above normal.
        """
        df_anom = df.copy()
        
        # Calculate mean & std for Salaries %
        sal_mean = df_anom['salaries_pct_revenue'].mean()
        sal_std = df_anom['salaries_pct_revenue'].std()
        df_anom['salaries_z_score'] = (df_anom['salaries_pct_revenue'] - sal_mean) / sal_std
        
        # Calculate mean & std for Supplies %
        sup_mean = df_anom['supplies_pct_revenue'].mean()
        sup_std = df_anom['supplies_pct_revenue'].std()
        df_anom['supplies_z_score'] = (df_anom['supplies_pct_revenue'] - sup_mean) / sup_std
        
        # Flag anomalies
        df_anom['salary_anomaly_flag'] = df_anom['salaries_z_score'].abs() > z_threshold
        df_anom['supply_anomaly_flag'] = df_anom['supplies_z_score'].abs() > z_threshold
        df_anom['is_anomaly'] = df_anom['salary_anomaly_flag'] | df_anom['supply_anomaly_flag']
        
        anomalies_found = df_anom[df_anom['is_anomaly']]
        logger.info(f"Anomaly Detection complete. Detected {len(anomalies_found)} expense ratio anomalies at Z-threshold >= {z_threshold}.")
        return df_anom

if __name__ == "__main__":
    kpis = HealthcareKPIEngine.compute_all_kpis()
    print("Latest Quarter Metrics:", kpis['latest'])
    df_anom = HealthcareKPIEngine.detect_expense_anomalies(kpis['historical_df'])
    print("Anomalies Found:", len(df_anom[df_anom['is_anomaly']]))
