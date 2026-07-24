import pytest
import pandas as pd
from sql_layer import SQLLayer
from forecasting_engine import HealthcareForecastingEngine, calculate_mape

def test_mape_calculation():
    y_true = pd.Series([100.0, 200.0, 300.0]).values
    y_pred = pd.Series([105.0, 190.0, 315.0]).values
    mape = calculate_mape(y_true, y_pred)
    assert 0.0 < mape < 10.0

def test_arima_evaluation():
    df_growth = SQLLayer.get_quarterly_growth_and_margins_sql()
    ops_df = SQLLayer.get_healthcare_operations_sql()
    df_full = pd.merge(df_growth, ops_df[['quarter', 'equivalent_admissions', 'calc_rev_per_eq_admission']], on='quarter')
    
    res = HealthcareForecastingEngine.evaluate_forecast_models(df_full)
    assert 'ARIMA_Model' in res['metrics']
    assert res['metrics']['ARIMA_Model']['MAPE'] < 10.0
