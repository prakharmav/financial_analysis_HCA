import pytest
from hca_results_scraper import HCAResultsScraper
from fred_api_client import FREDApiClient

def test_hca_scraper_fallback():
    scraper = HCAResultsScraper()
    assert scraper.fetch_quarterly_results(use_cache_on_failure=True) is True

def test_fred_api_fallback():
    client = FREDApiClient()
    df = client.fetch_macro_series()
    assert len(df) > 0
