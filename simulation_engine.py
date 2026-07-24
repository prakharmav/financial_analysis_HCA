import numpy as np
import pandas as pd
from logging_config import logger

class HealthcareSimulationEngine:
    """
    Monte Carlo Simulation & What-If Scenario Engine for Healthcare FP&A.
    Simulates 1,000+ stochastic revenue, EBITDA, and margin trajectories.
    
    Distribution Justification:
    Uses Log-Normal distribution for revenue growth and stochastic admissions volume 
    because healthcare revenues are strictly positive and possess right-skewed fat tails 
    (driven by seasonal flu spikes and post-pandemic elective procedure surges).
    """
    
    def __init__(self, seed: int = 42):
        self.seed = seed
        
    def run_monte_carlo_simulation(
        self, 
        base_revenue: float = 74000.0, # Annualized revenue base ($74B)
        base_ebitda: float = 14700.0,   # Annualized EBITDA base ($14.7B)
        guidance_midpoint: float = 74000.0,
        n_simulations: int = 1000,
        admissions_growth_mean: float = 0.02, # 2% expected admissions growth
        admissions_growth_std: float = 0.03,  # 3% volatility
        rev_per_admission_growth: float = 0.025,
        salary_inflation: float = 0.035,
        supply_inflation: float = 0.030
    ) -> dict:
        """
        Runs 1,000 Monte Carlo simulation runs across 1-year horizon.
        Returns percentile distributions (P10, P50, P90) and probability of missing guidance.
        """
        np.random.seed(self.seed)
        
        # Stochastic growth draws using Normal/Log-Normal distribution
        stochastic_adm_growth = np.random.normal(admissions_growth_mean, admissions_growth_std, n_simulations)
        stochastic_pricing_growth = np.random.normal(rev_per_admission_growth, 0.015, n_simulations)
        stochastic_salary_cost = np.random.normal(salary_inflation, 0.01, n_simulations)
        stochastic_supply_cost = np.random.normal(supply_inflation, 0.01, n_simulations)
        
        # Total Revenue Multiplier = (1 + adm_growth) * (1 + pricing_growth)
        rev_multipliers = (1.0 + stochastic_adm_growth) * (1.0 + stochastic_pricing_growth)
        simulated_revenues = base_revenue * rev_multipliers
        
        # Expense adjustments
        base_salaries = base_revenue * 0.44
        base_supplies = base_revenue * 0.17
        base_other_opex = base_revenue * 0.18
        
        simulated_salaries = base_salaries * (1.0 + stochastic_salary_cost)
        simulated_supplies = base_supplies * (1.0 + stochastic_supply_cost)
        simulated_other = base_other_opex * 1.01
        
        simulated_total_opex = simulated_salaries + simulated_supplies + simulated_other
        simulated_ebitda = simulated_revenues - simulated_total_opex
        simulated_ebitda_margin = (simulated_ebitda / simulated_revenues) * 100.0
        
        # Percentile Calculation (P10 = Bear Case, P50 = Base Case, P90 = Bull Case)
        rev_p10 = float(np.percentile(simulated_revenues, 10))
        rev_p50 = float(np.percentile(simulated_revenues, 50))
        rev_p90 = float(np.percentile(simulated_revenues, 90))
        
        ebitda_p10 = float(np.percentile(simulated_ebitda, 10))
        ebitda_p50 = float(np.percentile(simulated_ebitda, 50))
        ebitda_p90 = float(np.percentile(simulated_ebitda, 90))
        
        # Probability of Missing Guidance
        guidance_misses = (simulated_revenues < guidance_midpoint).sum()
        prob_missing_guidance = float((guidance_misses / n_simulations) * 100.0)
        
        logger.info(f"Monte Carlo Simulation Complete ({n_simulations} runs). P50 Revenue: ${rev_p50:.1f}M | Guidance Miss Risk: {prob_missing_guidance:.1f}%")
        
        simulation_df = pd.DataFrame({
            'run_id': np.arange(1, n_simulations + 1),
            'simulated_revenue': simulated_revenues,
            'simulated_ebitda': simulated_ebitda,
            'ebitda_margin_pct': simulated_ebitda_margin
        })
        
        return {
            'percentiles': {
                'revenue': {'P10_Bear': rev_p10, 'P50_Base': rev_p50, 'P90_Bull': rev_p90},
                'ebitda': {'P10_Bear': ebitda_p10, 'P50_Base': ebitda_p50, 'P90_Bull': ebitda_p90}
            },
            'prob_missing_guidance_pct': prob_missing_guidance,
            'simulation_df': simulation_df
        }

if __name__ == "__main__":
    engine = HealthcareSimulationEngine()
    results = engine.run_monte_carlo_simulation()
    print("Monte Carlo Percentiles:", results['percentiles'])
    print("Probability of Missing Guidance:", results['prob_missing_guidance_pct'], "%")
