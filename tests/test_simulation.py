import pytest
from simulation_engine import HealthcareSimulationEngine

def test_monte_carlo_simulation():
    engine = HealthcareSimulationEngine(seed=42)
    res = engine.run_monte_carlo_simulation(n_simulations=500)
    
    p = res['percentiles']['revenue']
    assert p['P10_Bear'] <= p['P50_Base'] <= p['P90_Bull']
    assert 0.0 <= res['prob_missing_guidance_pct'] <= 100.0

def test_dynamic_historical_ratios():
    engine = HealthcareSimulationEngine()
    ratios = engine.historical_ratios
    assert 'source_period' in ratios
    assert 0.30 < ratios['salary_pct_revenue'] < 0.60
    assert 0.10 < ratios['supply_pct_revenue'] < 0.30
    assert ratios['annualized_revenue'] > 50000.0

def test_ebitda_scenarios():
    engine = HealthcareSimulationEngine()
    scenarios = engine.run_scenario_analysis()
    df = scenarios['scenario_df']
    assert len(df) >= 3
    assert 'Assumption-based estimates' in scenarios['disclaimer']
    assert 'EBITDA Margin (%)' in df.columns

def test_2d_sensitivity_matrix():
    engine = HealthcareSimulationEngine()
    matrix = engine.generate_2d_sensitivity_matrix()
    assert matrix.shape[0] == 6 # 6 wage inflation rows
    assert matrix.shape[1] == 7 # 1 header col + 6 volume cols

