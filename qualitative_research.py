import os
import pandas as pd
from logging_config import logger

class QualitativeResearchBase:
    """
    Manages qualitative filings, earnings transcript summaries, and management commentary documents.
    """
    DOCS_DIR = "data/documents"
    
    @staticmethod
    def get_sample_filing_chunks() -> list[dict]:
        """
        Returns structured chunks from HCA 10-K, 10-Q filings, and Earnings Call Transcripts.
        """
        return [
            {
                "doc_id": "HCA_2024_10K_MDA",
                "source": "HCA 2024 Form 10-K (Item 7 - MD&A)",
                "quarter": "2024-Q4",
                "text": "Revenue growth of 7.2% in 2024 was primarily driven by a 4.1% increase in same-facility equivalent admissions and a 2.8% increase in revenue per equivalent admission. Salaries and benefits increased 6.8% due to wage inflation and contract labor normalization.",
                "topics": ["revenue_drivers", "salaries", "admissions"]
            },
            {
                "doc_id": "HCA_2024Q3_EARNINGS",
                "source": "HCA Q3 2024 Earnings Release & Transcript",
                "quarter": "2024-Q3",
                "text": "Q3 performance was impacted by severe weather events (Hurricanes Helene and Milton), which reduced admissions by an estimated 5000 equivalent admissions and increased facility repair OpEx by $50M.",
                "topics": ["anomalies", "weather", "opex_spikes"]
            },
            {
                "doc_id": "HCA_2025_GUIDANCE_COMMENTARY",
                "source": "HCA 2025 Annual Guidance Press Release",
                "quarter": "2025-Q1",
                "text": "Management expects 2025 full-year revenue guidance between $72.75B and $75.25B, supported by 2-3% equivalent admission growth and continued expansion of outpatient surgical centers.",
                "topics": ["guidance", "future_outlook", "outpatient"]
            },
            {
                "doc_id": "HCA_2023_SUPPLY_COST_NOTE",
                "source": "HCA 2023 Annual Report (Supply Chain Note)",
                "quarter": "2023-Q4",
                "text": "Medical supply chain pressures moderated in late 2023, bringing supply costs as a percentage of revenue down to 17.2% compared to peak pandemic levels of 18.5%.",
                "topics": ["supplies", "margin_recovery", "inflation"]
            }
        ]
