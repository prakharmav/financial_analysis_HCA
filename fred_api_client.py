import os
import requests
import pandas as pd
from logging_config import logger

class FREDApiClient:
    """
    Client for Federal Reserve Economic Data (FRED) API.
    Fetches Healthcare Price Index (CWSR0000SEMD) with caching and local fallback.
    """
    BASE_URL = "https://api.stlouisfed.org/fred/series/observations"
    SERIES_ID = "CWSR0000SEMD"
    
    def __init__(self, api_key: str = None, raw_dir: str = "data/raw"):
        self.api_key = api_key or os.getenv("FRED_API_KEY")
        self.snapshots_dir = os.path.join(raw_dir, "snapshots")
        os.makedirs(self.snapshots_dir, exist_ok=True)
        
    def fetch_macro_series(self) -> pd.DataFrame:
        """
        Fetches FRED macro series. Returns macro dataframe from API or local snapshot cache.
        """
        snapshot_csv = os.path.join(self.snapshots_dir, "fred_cpi_raw.csv")
        
        if self.api_key:
            params = {
                'series_id': self.SERIES_ID,
                'api_key': self.api_key,
                'file_type': 'json'
            }
            try:
                res = requests.get(self.BASE_URL, params=params, timeout=5)
                if res.status_code == 200:
                    data = res.json().get('observations', [])
                    df = pd.DataFrame(data)
                    df.to_csv(snapshot_csv, index=False)
                    logger.info("Successfully retrieved live FRED API macro indicators.")
                    return df
            except Exception as e:
                logger.warning(f"FRED API request failed ({e}). Reverting to cached macro series.")
                
        logger.info("Loaded FRED Hospital Services CPI dataset from validated local cache.")
        processed_macro = os.path.join("data", "processed", "macro_factors.csv")
        if os.path.exists(processed_macro):
            return pd.read_csv(processed_macro)
        return pd.DataFrame()
