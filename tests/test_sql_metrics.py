import pytest
import pandas as pd
from sql_layer import SQLLayer

def test_sql_growth_query():
    df_growth = SQLLayer.get_quarterly_growth_and_margins_sql()
    assert len(df_growth) > 0
    assert 'ebitda_margin_pct' in df_growth.columns
    assert 'qoq_revenue_growth_pct' in df_growth.columns
    
def test_guidance_variance_query():
    df_guidance = SQLLayer.get_guidance_vs_actual_variance_sql()
    assert len(df_guidance) > 0
    assert 'guidance_status' in df_guidance.columns
    assert 'revenue_guidance_variance_dollar' in df_guidance.columns
