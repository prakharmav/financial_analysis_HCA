import os
import pandas as pd
from hca_results_scraper import HCAResultsScraper
from fred_api_client import FREDApiClient
from logging_config import logger

def collect_all_data() -> bool:
    """
    Orchestrates Phase 0 Data Acquisition:
    1. Scrapes/loads HCA quarterly results and guidance.
    2. Ingests FRED macroeconomic series.
    3. Verifies processed data existence and source registry.
    """
    logger.info("=================== PHASE 0: DATA ACQUISITION ===================")
    
    scraper = HCAResultsScraper()
    scraper_success = scraper.fetch_quarterly_results()
    
    fred_client = FREDApiClient()
    macro_df = fred_client.fetch_macro_series()
    
    # Check processed CSV existence
    required_files = [
        "data/processed/quarterly_financials.csv",
        "data/processed/quarterly_operations.csv",
        "data/processed/annual_guidance.csv",
        "data/processed/macro_factors.csv",
        "data/source_registry.csv"
    ]
    
    missing = [f for f in required_files if not os.path.exists(f)]
    if missing:
        logger.error(f"Data acquisition incomplete. Missing required files: {missing}")
        return False
        
    logger.info(f"Phase 0 complete. All 4 processed datasets and source registry verified.")
    return True

if __name__ == "__main__":
    collect_all_data()
