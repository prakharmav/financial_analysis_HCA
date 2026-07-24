import pytest
import os
import pandas as pd
from data_loader import validate_and_reconcile_data, build_sqlite_database

def test_processed_files_exist():
    assert os.path.exists("data/processed/quarterly_financials.csv")
    assert os.path.exists("data/processed/quarterly_operations.csv")
    assert os.path.exists("data/processed/annual_guidance.csv")

def test_data_reconciliation():
    fin_df = pd.read_csv("data/processed/quarterly_financials.csv")
    ops_df = pd.read_csv("data/processed/quarterly_operations.csv")
    gui_df = pd.read_csv("data/processed/annual_guidance.csv")
    
    assert len(fin_df) >= 36
    assert validate_and_reconcile_data(fin_df, ops_df, gui_df) is True

def test_database_build():
    assert build_sqlite_database() is True
    assert os.path.exists("data/healthcare_fpna.db")
