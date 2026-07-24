import pytest
from eda_analysis import HealthcareEDA

def test_eda_execution():
    eda = HealthcareEDA()
    res = eda.run_full_eda()
    assert res['sample_size'] >= 36
    assert 'descriptive_stats' in res
    assert 'correlation_matrix' in res
    assert len(res['key_insights']) > 0
