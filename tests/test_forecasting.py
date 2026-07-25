import pytest
import numpy as np
import pandas as pd
from sql_layer import SQLLayer
from forecasting_engine import HealthcareForecastingEngine, calculate_mape

def test_mape_calculation():
    y_true = np.array([100.0, 200.0, 300.0])
    y_pred = np.array([105.0, 190.0, 315.0])
    mape = calculate_mape(y_true, y_pred)
    assert 0.0 < mape < 10.0

def test_zero_mape_safety():
    y_true = np.array([0.0, 100.0, 200.0])
    y_pred = np.array([5.0, 105.0, 195.0])
    mape = calculate_mape(y_true, y_pred)
    assert np.isfinite(mape)

def test_naive_baselines():
    y_train = np.array([100.0, 110.0, 105.0, 120.0, 115.0])
    reg_naive = HealthcareForecastingEngine.predict_naive_regular(y_train, steps=4)
    assert len(reg_naive) == 4
    assert np.all(reg_naive == 115.0)
    
    seas_naive = HealthcareForecastingEngine.predict_naive_seasonal(y_train, steps=4, seasonal_period=4)
    assert len(seas_naive) == 4
    assert seas_naive[0] == 110.0 # 4 quarters back from index 4 is index 1

def test_rolling_validation():
    df_growth = SQLLayer.get_quarterly_growth_and_margins_sql()
    ops_df = SQLLayer.get_healthcare_operations_sql()
    df_full = pd.merge(df_growth, ops_df[['quarter', 'equivalent_admissions', 'calc_rev_per_eq_admission']], on='quarter')
    
    res = HealthcareForecastingEngine.evaluate_rolling_validation(df_full, n_folds=4, forecast_horizon=4)
    assert 'overall_summary' in res
    assert len(res['fold_details']) == 4
    assert 'Regular_Naive' in res['overall_summary']
    assert 'Seasonal_Naive' in res['overall_summary']
    assert 'ARIMA_1_1_1' in res['overall_summary']
    assert 'SARIMA_1_1_1_4' in res['overall_summary']
    
    for m_name, metrics in res['overall_summary'].items():
        assert 'MAE_mean' in metrics
        assert 'RMSE_mean' in metrics
        assert 'MAPE_mean' in metrics
        assert metrics['MAPE_mean'] >= 0.0

