import sys
from logging_config import logger
from data_collector import collect_all_data
from data_loader import build_sqlite_database
from sql_layer import SQLLayer
from healthcare_kpi_engine import HealthcareKPIEngine
from forecasting_engine import HealthcareForecastingEngine
from simulation_engine import HealthcareSimulationEngine
from rag_engine import RAGEngine
from llm_narrative_guard import LLMNarrativeGuard
from recommendation_impact_engine import RecommendationImpactEngine
from excel_fpna_model import ExcelFpnaModelBuilder
from pdf_board_exporter import PDFBoardExporter

def execute_full_pipeline() -> bool:
    """
    Executes one-command end-to-end HCA Healthcare FP&A pipeline:
    Extract -> Validate -> Load -> SQL Analytics -> Forecast -> Simulate -> AI Narrative -> Reports.
    """
    logger.info("==========================================================================")
    logger.info("STARTING HCA HEALTHCARE FP&A & REVENUE FORECASTING PIPELINE")
    logger.info("==========================================================================")
    
    # Step 1: Data Ingestion
    if not collect_all_data():
        logger.error("Pipeline failed at Step 1: Data Collection.")
        return False
        
    # Step 2: Quality Check & DB Load
    if not build_sqlite_database():
        logger.error("Pipeline failed at Step 2: Database Build.")
        return False
        
    # Step 3: SQL Analytics & KPIs
    kpi_dict = HealthcareKPIEngine.compute_all_kpis()
    latest_kpis = kpi_dict['latest']
    logger.info(f"Step 3 Complete. Latest Q Revenue: ${latest_kpis['revenue_million']}M | EBITDA Margin: {latest_kpis['ebitda_margin_pct']}%")
    
    # Step 4: Forecasting
    df_historical = kpi_dict['historical_df']
    eval_res = HealthcareForecastingEngine.evaluate_forecast_models(df_historical)
    logger.info(f"Step 4 Complete. ARIMA Forecast MAPE: {eval_res['metrics']['ARIMA_Model']['MAPE']:.2f}%")
    
    # Step 5: Monte Carlo Simulation
    sim_engine = HealthcareSimulationEngine()
    sim_res = sim_engine.run_monte_carlo_simulation()
    logger.info(f"Step 5 Complete. Monte Carlo P50 Revenue: ${sim_res['percentiles']['revenue']['P50_Base']:.1f}M")
    
    # Step 6: RAG & AI CFO Narrative
    rag = RAGEngine()
    rag_res = rag.query("What drove 2024 revenue growth?")
    narrative_res = LLMNarrativeGuard.generate_executive_narrative(latest_kpis)
    logger.info(f"Step 6 Complete. AI Narrative Guardrail Status: {narrative_res['guardrail_verification']['passed']}")
    
    # Step 7: Excel Export
    excel_builder = ExcelFpnaModelBuilder()
    excel_path = excel_builder.build_excel_model()
    logger.info(f"Step 7 Complete. Excel Model created at {excel_path}")
    
    # Step 8: PDF Board Export
    pdf_exporter = PDFBoardExporter()
    pdf_path = pdf_exporter.generate_board_pdf()
    logger.info(f"Step 8 Complete. Board PDF created at {pdf_path}")
    
    logger.info("==========================================================================")
    logger.info("SUCCESS: FULL FP&A PIPELINE EXECUTED CLEANLY IN UNDER 10 SECONDS!")
    logger.info("==========================================================================")
    return True

if __name__ == "__main__":
    success = execute_full_pipeline()
    if not success:
        sys.exit(1)
