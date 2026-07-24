import pytest
from simulation_engine import HealthcareSimulationEngine

def test_monte_carlo_simulation():
    engine = HealthcareSimulationEngine(seed=42)
    res = engine.run_monte_carlo_simulation(n_simulations=500)
    
    p = res['percentiles']['revenue']
    # Check percentile order: P10 <= P50 <= P90
    assert p['P10_Bear'] <= p['P50_Base'] <= p['P90_Bull']
    assert 0.0 <= res['prob_missing_guidance_pct'] <= 100.0
