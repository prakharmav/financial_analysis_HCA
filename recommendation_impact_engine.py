import os
import pandas as pd
from logging_config import logger

class RecommendationImpactEngine:
    """
    FischerJordan Recommendation & Impact Engine.
    Structures strategic business problems into actionable, scenario-quantified consulting recommendations.
    """
    
    @staticmethod
    def get_recommendations_matrix() -> pd.DataFrame:
        """
        Returns structured consulting recommendations dataframe.
        """
        recommendations = [
            {
                "recommendation_id": "REC-HCA-001",
                "business_problem": "Contract labor wage inflation causing Salary/Revenue ratio spike in Q3/Q4",
                "supporting_metric": "Salaries & Benefits ratio exceeded 45.0% historical baseline in Q3",
                "supporting_document_citation": "HCA 2024 Form 10-K (Item 7 MD&A)",
                "root_cause_or_hypothesis": "Post-pandemic nursing shortages increased reliance on third-party staffing agencies at premium hourly rates",
                "recommended_action": "Expand internal regional nursing float pools and optimize shift scheduling across same-market facilities",
                "scenario_assumptions": "25% reduction in premium contract labor hours across 190 hospitals",
                "estimated_revenue_impact_million": 0.0,
                "estimated_cost_impact_million": -185.0, # Cost savings
                "estimated_ebitda_impact_million": 185.0, # EBITDA expansion
                "implementation_kpi": "Salaries & Benefits % of Revenue < 44.0%",
                "measurement_period": "Q1 2026 - Q4 2026 (4 Quarters)",
                "owner_or_function": "VP Clinical Operations & Workforce Management",
                "status": "PROPOSED",
                "confidence": "HIGH",
                "limitations": "Subject to regional healthcare wage competition and local nurse availability"
            },
            {
                "recommendation_id": "REC-HCA-002",
                "business_problem": "Outpatient surgery market share expansion opportunity",
                "supporting_metric": "Revenue per equivalent admission is 30% higher in outpatient surgical centers",
                "supporting_document_citation": "HCA 2025 Annual Guidance Press Release",
                "root_cause_or_hypothesis": "Payers and patients preferring lower-cost ambulatory surgery centers (ASCs) for elective procedures",
                "recommended_action": "Accelerate development of 15 new outpatient surgery centers in high-growth Sunbelt markets",
                "scenario_assumptions": "15 new ASCs operating at 70% capacity by Q3 2026",
                "estimated_revenue_impact_million": 320.0,
                "estimated_cost_impact_million": 140.0,
                "estimated_ebitda_impact_million": 180.0,
                "implementation_kpi": "Outpatient Surgery Volume Growth > 5.0% YoY",
                "measurement_period": "Q2 2026 - Q4 2027",
                "owner_or_function": "Chief Strategy Officer & Business Development",
                "status": "UNDER_REVIEW",
                "confidence": "MEDIUM_HIGH",
                "limitations": "Capital expenditure requirement of $250M for facility build-outs"
            }
        ]
        
        df = pd.DataFrame(recommendations)
        logger.info(f"Recommendation Engine initialized with {len(df)} quantified consulting recommendations.")
        return df

    @classmethod
    def export_impact_tracker_excel(cls, output_path: str = "reports/recommendation_impact_tracker.xlsx") -> str:
        """
        Exports recommendation impact matrix to standalone Excel tracker.
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df = cls.get_recommendations_matrix()
        df.to_excel(output_path, index=False)
        logger.info(f"Recommendation Impact Tracker saved to {output_path}")
        return output_path

if __name__ == "__main__":
    df_rec = RecommendationImpactEngine.get_recommendations_matrix()
    RecommendationImpactEngine.export_impact_tracker_excel()
    print("Recommendation Impact Matrix Sample:")
    print(df_rec[['recommendation_id', 'business_problem', 'estimated_ebitda_impact_million']])
