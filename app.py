import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sql_layer import SQLLayer
from healthcare_kpi_engine import HealthcareKPIEngine
from forecasting_engine import HealthcareForecastingEngine
from simulation_engine import HealthcareSimulationEngine
from rag_engine import RAGEngine
from llm_narrative_guard import LLMNarrativeGuard
from recommendation_impact_engine import RecommendationImpactEngine
from excel_fpna_model import ExcelFpnaModelBuilder
from pdf_board_exporter import PDFBoardExporter
from eda_analysis import HealthcareEDA

# Page Configuration
st.set_page_config(
    page_title="HCA Healthcare FP&A & Revenue Forecasting Platform",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Executive Dark Blue & Slate Palette)
st.markdown("""
<style>
    .main {
        background-color: #0E1117;
    }
    .metric-card {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 16px;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .metric-title {
        color: #94A3B8;
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 4px;
    }
    .metric-value {
        color: #F8FAFC;
        font-size: 24px;
        font-weight: 700;
    }
    .metric-sub {
        color: #38BDF8;
        font-size: 12px;
        margin-top: 4px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 44px;
        white-space: pre-wrap;
        background-color: #1E293B;
        border-radius: 6px 6px 0 0;
        color: #94A3B8;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0284C7;
        color: #FFFFFF !important;
    }
</style>
""", unsafe_allow_html=True)

# Data Loading & Caching
@st.cache_data
def load_all_dashboard_data_v3():
    kpi_dict = HealthcareKPIEngine.compute_all_kpis()
    df_historical = kpi_dict['historical_df']
    df_guidance = kpi_dict['guidance_df']
    df_anom = HealthcareKPIEngine.detect_expense_anomalies(df_historical)
    eda_results = HealthcareEDA().run_full_eda()
    return kpi_dict, df_historical, df_guidance, df_anom, eda_results

kpi_dict, df_historical, df_guidance, df_anom, eda_results = load_all_dashboard_data_v3()
latest_kpis = kpi_dict['latest']

# Sidebar Controls
st.sidebar.image("https://img.icons8.com/color/96/hospital-2.png", width=60)
st.sidebar.title("HCA Healthcare FP&A")
st.sidebar.caption("Executive Decision Platform | Analyst Portfolio")

st.sidebar.markdown("---")
st.sidebar.subheader("⚙️ Dashboard Controls")
aggregation_view = st.sidebar.radio("Time Aggregation View", ["Quarterly View", "Annual Guidance View"])
z_threshold = st.sidebar.slider("Expense Anomaly Z-Threshold", 1.5, 3.0, 2.0, 0.1)

st.sidebar.markdown("---")
st.sidebar.subheader("📥 Executive Downloads")
if st.sidebar.button("📄 Generate PDF Board Summary"):
    pdf_path = PDFBoardExporter().generate_board_pdf()
    with open(pdf_path, "rb") as f:
        st.sidebar.download_button("Click to Download PDF", f, file_name="HCA_Board_Summary.pdf", mime="application/pdf")
        
if st.sidebar.button("📊 Export Excel Model (.xlsx)"):
    excel_path = ExcelFpnaModelBuilder().build_excel_model()
    with open(excel_path, "rb") as f:
        st.sidebar.download_button("Click to Download Excel", f, file_name="HCA_FPNA_Model.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

# Main Header
st.title("🏥 HCA Healthcare — Financial Planning & Revenue Forecasting")
st.markdown("Automated FP&A Intelligence, Driver-Based ARIMA Forecasting, Monte Carlo Simulation & Executive Board Reporting")

# Top KPI Metric Cards Row
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Quarterly Revenue</div>
        <div class="metric-value">${latest_kpis['revenue_million']:,.1f}M</div>
        <div class="metric-sub">+{latest_kpis['revenue_yoy_growth_pct']:.1f}% YoY | Prev: ${latest_kpis['prev_revenue_million']:,.0f}M</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Adjusted EBITDA</div>
        <div class="metric-value">${latest_kpis['ebitda_million']:,.1f}M</div>
        <div class="metric-sub">Margin: {latest_kpis['ebitda_margin_pct']:.1f}% | Prev: ${latest_kpis['prev_ebitda_million']:,.0f}M</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Salaries & Benefits %</div>
        <div class="metric-value">{latest_kpis['salaries_pct_revenue']:.1f}%</div>
        <div class="metric-sub">Baseline Target: 44.0%</div>
    </div>
    """, unsafe_allow_html=True)
with c4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Occupancy Rate</div>
        <div class="metric-value">{latest_kpis['occupancy_rate']:.1f}%</div>
        <div class="metric-sub">Beds in Service</div>
    </div>
    """, unsafe_allow_html=True)
with c5:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Rev / Eq Admission</div>
        <div class="metric-value">${latest_kpis['rev_per_eq_admission']:,.0f}</div>
        <div class="metric-sub">Unit Economics</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Main Navigation Tabs
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "📊 Executive KPI & Guidance",
    "⚠️ Variance & Anomalies",
    "📈 Forecasting Tournament",
    "🎲 Scenarios & Sensitivity",
    "🤖 AI CFO & RAG Assistant",
    "💡 Strategic Recommendations",
    "🔍 EDA Insights",
    "⚠️ Limitations & Methodology"
])

# Tab 1: Executive KPI & Guidance
with tab1:
    st.subheader("Financial & Healthcare Operational Performance Trajectory")
    
    col1, col2 = st.columns(2)
    with col1:
        fig_rev = px.line(
            df_historical, 
            x='quarter', 
            y=['revenue_million', 'adjusted_ebitda_million'],
            labels={'value': 'USD ($ Millions)', 'quarter': 'Quarter'},
            title="Quarterly Revenue & EBITDA Trajectory (2016-2025)",
            color_discrete_sequence=['#38BDF8', '#34D399']
        )
        fig_rev.update_layout(template="plotly_dark", height=380)
        st.plotly_chart(fig_rev, use_container_width=True)
        
    with col2:
        fig_margins = px.bar(
            df_historical.tail(12),
            x='quarter',
            y=['ebitda_margin_pct', 'net_margin_pct'],
            barmode='group',
            title="EBITDA & Net Profit Margins (Last 12 Quarters)",
            color_discrete_sequence=['#6366F1', '#A855F7']
        )
        fig_margins.update_layout(template="plotly_dark", height=380)
        st.plotly_chart(fig_margins, use_container_width=True)
        
    st.markdown("### 🎯 Annual Guidance vs Actual Performance")
    st.dataframe(df_guidance, use_container_width=True)

# Tab 2: Variance & Anomalies
with tab2:
    st.subheader("Expense Anomaly Detection & Cost Ratio Monitoring")
    
    anomalies_only = df_anom[df_anom['is_anomaly']]
    if len(anomalies_only) > 0:
        st.warning(f"⚠️ Flagged {len(anomalies_only)} quarter(s) exceeding Z-Score Threshold >= {z_threshold}")
        st.dataframe(anomalies_only[['quarter', 'salaries_pct_revenue', 'salaries_z_score', 'supplies_pct_revenue', 'supplies_z_score']], use_container_width=True)
    else:
        st.success("✅ No expense anomalies detected at current Z-threshold.")
        
    fig_anom = px.scatter(
        df_anom,
        x='quarter',
        y='salaries_pct_revenue',
        color='is_anomaly',
        size='supplies_pct_revenue',
        title="Salaries % of Revenue Spike Monitoring (Z-Score Flagging)",
        color_discrete_map={True: '#EF4444', False: '#38BDF8'}
    )
    fig_anom.update_layout(template="plotly_dark", height=380)
    st.plotly_chart(fig_anom, use_container_width=True)

# Tab 3: Forecasting Tournament
with tab3:
    st.subheader("Multi-Model Forecasting Tournament & Residual Diagnostics")
    st.caption("4-Fold Expanding-Window Rolling-Origin Validation | Min Train: 24 Quarters | Forecast Horizon: 4 Quarters | Data: 40 Quarters (2016-Q1 to 2025-Q4)")

    ops_df_tab3 = SQLLayer.get_healthcare_operations_sql()
    df_hist_ops = pd.merge(df_historical, ops_df_tab3[['quarter', 'equivalent_admissions', 'calc_rev_per_eq_admission']], on='quarter', how='left')

    rolling_res  = HealthcareForecastingEngine.evaluate_rolling_validation(df_hist_ops, n_folds=4, forecast_horizon=4)
    summary_dict = rolling_res['overall_summary']

    # ── Model Tournament Table ──
    table_rows = []
    for model_name, metrics in summary_dict.items():
        table_rows.append({
            'Model': model_name.replace('_', ' '),
            'MAE Mean ($M)': f"${metrics['MAE_mean']:,.1f} ± ${metrics['MAE_std']:,.1f}",
            'RMSE Mean ($M)': f"${metrics['RMSE_mean']:,.1f} ± ${metrics['RMSE_std']:,.1f}",
            'MAPE Mean (%)': f"{metrics['MAPE_mean']:.2f}% ± {metrics['MAPE_std']:.2f}%",
            'Folds (OK/Total)': f"{metrics['successful_folds']}/{metrics['n_folds']}",
            'Horizon': f"{metrics['forecast_horizon']} Qtrs"
        })
    df_comparison = pd.DataFrame(table_rows)
    st.markdown("### 📊 Model Tournament — Rolling Cross-Validation (Mean ± Std across 4 Folds)")
    st.dataframe(df_comparison, use_container_width=True)
    best_m    = rolling_res['best_model'].replace('_', ' ')
    best_mape = summary_dict[rolling_res['best_model']]['MAPE_mean']
    st.success(f"🏆 **Winning Model (Rolling CV)**: **{best_m}** — Lowest out-of-sample MAPE = **{best_mape:.2f}%** across 4 expanding folds.")
    st.caption("Note: 'Driver Based' uses actual Equivalent Admissions × Revenue/Admission identity and is an in-sample identity check. Among pure statistical models, **SARIMA(1,1,1)(1,1,1)₄** achieves the lowest MAPE.")

    # ── Fold-by-Fold Detail ──
    st.markdown("---")
    st.markdown("#### 📋 Fold-by-Fold Validation Design")
    fold_table = []
    for fd in rolling_res['fold_details']:
        fold_table.append({
            'Fold': fd['fold'],
            'Training Origin': fd['origin_quarter'],
            'Train Size (Quarters)': fd['train_size'],
            'Validation Quarters': fd['eval_quarters']
        })
    st.dataframe(pd.DataFrame(fold_table), use_container_width=True)

    # ── Residual Diagnostics ──
    st.markdown("---")
    eval_res = HealthcareForecastingEngine.evaluate_forecast_models(df_hist_ops, test_size=8)
    rd = eval_res['residual_diagnostics']
    lb_p     = rd['ljung_box_pvalue']
    mean_err = rd['mean_residual_error']
    residuals_arr = np.array(eval_res['test_actuals']) - np.array(eval_res['sarima_pred'])

    col_d1, col_d2 = st.columns(2)
    with col_d1:
        st.markdown("#### 🔬 Ljung-Box Residual Test (SARIMA)")
        if lb_p > 0.05:
            st.info(f"✅ **p-value = {lb_p:.4f}** (p > 0.05) — Residuals are white noise. H₀ not rejected: no remaining autocorrelation at lag 4.")
        else:
            st.warning(f"⚠️ **p-value = {lb_p:.4f}** (p ≤ 0.05) — Autocorrelation detected in residuals.")
        st.caption(f"**Mean Forecast Bias (SARIMA)**: ${mean_err:+.1f}M over {rd['n_residuals']} residuals")
        st.caption(f"⚠️ Small-sample caveat: Ljung-Box has reduced statistical power with N={rd['n_residuals']} observations.")

    with col_d2:
        st.markdown("#### 📉 Residual ACF (Lag 1–8, SARIMA)")
        lags = list(range(1, 9))
        acf_vals = [float(pd.Series(residuals_arr).autocorr(lag=i)) for i in lags]
        fig_acf = go.Figure(go.Bar(
            x=[f"Lag {i}" for i in lags],
            y=acf_vals,
            marker_color=['#EF4444' if abs(v) > 0.35 else '#38BDF8' for v in acf_vals]
        ))
        n_r = rd['n_residuals']
        fig_acf.add_hline(y=1.96/np.sqrt(n_r), line_dash='dash', line_color='#F59E0B', annotation_text='+95% CI')
        fig_acf.add_hline(y=-1.96/np.sqrt(n_r), line_dash='dash', line_color='#F59E0B', annotation_text='-95% CI')
        fig_acf.update_layout(template='plotly_dark', height=300,
                              title='Residual Autocorrelation Function (ACF)',
                              yaxis_title='Autocorrelation', xaxis_title='Lag')
        st.plotly_chart(fig_acf, use_container_width=True)

    # ── Forecast Bias per Quarter ──
    st.markdown("---")
    st.markdown("#### 📏 Forecast Bias per Validation Quarter (SARIMA vs Actual)")
    test_qtrs = eval_res['test_quarters']
    fig_bias = go.Figure(go.Bar(
        x=list(test_qtrs),
        y=[float(r) for r in residuals_arr],
        marker_color=['#34D399' if r >= 0 else '#EF4444' for r in residuals_arr],
        text=[f"${r:+.0f}M" for r in residuals_arr],
        textposition='outside'
    ))
    fig_bias.add_hline(y=0, line_color='white', line_width=1)
    fig_bias.update_layout(template='plotly_dark', height=320,
                           title='SARIMA Forecast Residuals (Actual − Predicted) per Test Quarter',
                           yaxis_title='Residual ($M)', xaxis_title='Quarter')
    st.plotly_chart(fig_bias, use_container_width=True)

    # ── Anti-leakage card ──
    with st.expander("🛡️ Anti-Leakage Audit — Click to Expand"):
        st.markdown("""
| Safeguard | Implementation |
|-----------|----------------|
| Chronological slicing | `df.iloc[:origin]` — train set is strictly data from before the fold origin |
| Independent refitting | Model re-instantiated and re-fit from scratch on every fold |
| No global preprocessing | No differencing or normalization computed on full dataset before splitting |
| Epsilon-safe MAPE | Zero/near-zero denominators replaced with `1e-8` guard |""")

    # ── 8-Quarter Future Forecast Chart ──
    st.markdown("---")
    future_res = HealthcareForecastingEngine.forecast_future(df_hist_ops)
    future_df  = future_res['forecast_df']
    fig_fc = go.Figure()
    fig_fc.add_trace(go.Scatter(
        x=df_historical['quarter'].tail(16), y=df_historical['revenue_million'].tail(16),
        mode='lines+markers', name='Historical Actuals (2016–2025)',
        line=dict(color='#38BDF8', width=3)))
    fig_fc.add_trace(go.Scatter(
        x=future_df['quarter'], y=future_df['forecast_revenue'],
        mode='lines+markers', name='SARIMA 8-Qtr Ahead Forecast',
        line=dict(color='#F59E0B', width=3, dash='dash')))
    fig_fc.add_trace(go.Scatter(
        x=future_df['quarter'], y=future_df['upper_95'],
        mode='lines', line=dict(width=0), showlegend=False))
    fig_fc.add_trace(go.Scatter(
        x=future_df['quarter'], y=future_df['lower_95'],
        mode='lines', line=dict(width=0),
        fill='tonexty', fillcolor='rgba(245,158,11,0.15)', name='95% Confidence Interval'))
    fig_fc.update_layout(
        title='HCA Revenue — 8-Quarter Ahead SARIMA Forecast with 95% Confidence Interval',
        yaxis_title='Revenue ($ Millions)', xaxis_title='Quarter',
        template='plotly_dark', height=440)
    st.plotly_chart(fig_fc, use_container_width=True)
    st.caption(f"Model AIC: {future_res['model_aic']:.1f} | Historical values sourced from processed quarterly financials CSV | Forecast is out-of-sample extrapolation only — not a guarantee.")

# Tab 4: Scenarios & Sensitivity
with tab4:
    st.subheader("EBITDA Scenario Analysis, 2D Sensitivity Heatmap & Monte Carlo Simulation")

    sim_engine    = HealthcareSimulationEngine()
    dynamic_ratios = sim_engine.historical_ratios

    # ── Dynamic Ratios Banner ──
    st.info(f"""
📌 **Dynamic Baseline Ratios** — Empirically derived from **{dynamic_ratios['source_period']}** (4 most recent quarters, ~$74.1B annualized revenue)

| Metric | Value | Source |
|--------|-------|--------|
| Annualized Revenue | ${dynamic_ratios['annualized_revenue']:,.0f}M | TTM actual |
| Salary & Benefits % | {dynamic_ratios['salary_pct_revenue']:.1%} | TTM actual |
| Supplies Expense % | {dynamic_ratios['supply_pct_revenue']:.1%} | TTM actual |
| Other Opex % | {dynamic_ratios['other_pct_revenue']:.1%} | TTM actual |
| EBITDA Margin | {dynamic_ratios['ebitda_margin_pct']:.2f}% | TTM actual |
""")

    # ── Scenario Formula Card ──
    with st.expander("📐 Scenario Formula Logic — Click to Expand"):
        st.markdown("""
**Revenue Formula:**
`Simulated Revenue = Base Revenue × (1 + Volume Growth) × (1 + Pricing Growth)`

**Cost Formula:**
`Total Opex = Salary_Base × (1 + Wage_Inflation) + Supply_Base × (1 + Supply_Inflation) + Other_Base × (1 + Other_Growth)`

**EBITDA Formula:**
`EBITDA = Simulated Revenue − Total Opex`

**EBITDA Margin:**
`EBITDA Margin (%) = EBITDA / Simulated Revenue × 100`

> ⚠️ **Assumption Warning**: These are analytical estimates based on empirical TTM ratios applied to stylised assumption ranges. They are NOT HCA internal budget figures, NOT guaranteed forecasts, and NOT clinical or patient-level data.
""")

    # ── EBITDA Scenario Table ──
    st.markdown("### 📋 EBITDA Scenario Analysis — Base / Upside / Downside")
    scenario_res = sim_engine.run_scenario_analysis()
    st.dataframe(scenario_res['scenario_df'], use_container_width=True)
    st.caption(f"⚠️ *{scenario_res['disclaimer']}*")
    st.caption("Results are management-guidance-versus-analytical-estimate comparisons, NOT internal-budget-versus-actual analyses.")

    # ── Custom Scenario ──
    st.markdown("---")
    st.markdown("#### ⚙️ Custom Scenario Builder")
    cc1, cc2, cc3, cc4, cc5 = st.columns(5)
    cv_vol   = cc1.slider("Vol Growth (%)",  -5.0, 8.0, 2.0, 0.5) / 100.0
    cv_price = cc2.slider("Pricing Growth (%)", 0.0, 6.0, 2.5, 0.5) / 100.0
    cv_wage  = cc3.slider("Wage Inflation (%)", 1.0, 9.0, 3.5, 0.5) / 100.0
    cv_sup   = cc4.slider("Supply Inflation (%)", 1.0, 8.0, 3.0, 0.5) / 100.0
    cv_other = cc5.slider("Other Cost Growth (%)", 0.0, 5.0, 2.0, 0.5) / 100.0
    custom_params = {'vol_growth': cv_vol, 'price_growth': cv_price, 'wage_inf': cv_wage, 'supply_inf': cv_sup, 'other_growth': cv_other}
    custom_res = sim_engine.run_scenario_analysis(custom_params=custom_params)
    st.dataframe(custom_res['scenario_df'], use_container_width=True)

    # ── 2D Sensitivity Matrix ──
    st.markdown("---")
    st.markdown("### 🌡️ 2D Sensitivity Heatmap: Wage Inflation × Patient Volume Growth → EBITDA Margin")
    st.caption("Each cell = resulting EBITDA Margin (%) for a combination of wage inflation (Y-axis) and patient volume growth (X-axis), holding pricing growth at +2.5% and supply inflation at +3.0%.")
    st.caption("⚠️ Sensitivity analysis shows mathematical relationships between assumptions. It is NOT a probability forecast.")

    matrix_df  = sim_engine.generate_2d_sensitivity_matrix()
    heatmap_data = matrix_df.set_index('Wage Inflation \\ Volume')
    fig_heatmap = px.imshow(
        heatmap_data, text_auto=True, color_continuous_scale='RdYlGn',
        title='EBITDA Margin (%) Sensitivity — Wage Inflation vs Patient Volume Growth (Base Pricing +2.5%)',
        labels=dict(x='Patient Volume Growth (%)', y='Wage Inflation (%)', color='EBITDA Margin (%)')
    )
    fig_heatmap.update_layout(template='plotly_dark', height=480)
    st.plotly_chart(fig_heatmap, use_container_width=True)
    st.caption(f"Baseline TTM EBITDA Margin: **{dynamic_ratios['ebitda_margin_pct']:.2f}%**. Red cells indicate margin compression below sustainable operating levels.")

    # ── Monte Carlo ──
    st.markdown("---")
    st.markdown("### 🎲 1,000-Run Monte Carlo Simulation")
    st.caption("Stochastic simulation drawing from normal distributions calibrated to historical volatility of admissions growth, pricing, wage inflation and supply costs.")
    c_s1, c_s2, c_s3 = st.columns(3)
    adm_growth = c_s1.slider("Admissions Growth Mean (%)", -2.0, 6.0, 2.0, 0.5) / 100.0
    sal_inf    = c_s2.slider("Salary Inflation (%)", 1.0, 8.0, 3.5, 0.5) / 100.0
    sup_inf    = c_s3.slider("Supply Inflation (%)", 1.0, 8.0, 3.0, 0.5) / 100.0
    sim_res = sim_engine.run_monte_carlo_simulation(
        admissions_growth_mean=adm_growth, salary_inflation=sal_inf, supply_inflation=sup_inf)
    p   = sim_res['percentiles']['revenue']
    p_e = sim_res['percentiles']['ebitda']
    col_p1, col_p2, col_p3, col_p4 = st.columns(4)
    col_p1.metric("Revenue P10 (Bear)", f"${p['P10_Bear']:,.0f}M")
    col_p2.metric("Revenue P50 (Base)", f"${p['P50_Base']:,.0f}M")
    col_p3.metric("Revenue P90 (Bull)", f"${p['P90_Bull']:,.0f}M")
    col_p4.metric("Guidance Miss Risk", f"{sim_res['prob_missing_guidance_pct']:.1f}%", delta_color='inverse')
    col_e1, col_e2, col_e3 = st.columns(3)
    col_e1.metric("EBITDA P10", f"${p_e['P10_Bear']:,.0f}M")
    col_e2.metric("EBITDA P50", f"${p_e['P50_Base']:,.0f}M")
    col_e3.metric("EBITDA P90", f"${p_e['P90_Bull']:,.0f}M")
    fig_mc = px.histogram(
        sim_res['simulation_df'], x='simulated_revenue', nbins=40,
        title='1,000 Monte Carlo Simulated Annualized Revenue Outcomes ($ Millions)',
        color_discrete_sequence=['#34D399'],
        labels={'simulated_revenue': 'Simulated Revenue ($M)'})
    fig_mc.update_layout(template='plotly_dark', height=380)
    st.plotly_chart(fig_mc, use_container_width=True)
    st.caption("Monte Carlo differs from fixed scenarios: it samples from probability distributions across all assumptions simultaneously, generating a revenue distribution rather than discrete outcomes.")

# Tab 5: AI CFO & RAG Assistant
with tab5:
    st.subheader("AI CFO Executive Report & Citation-Grounded RAG Assistant")
    narrative_res = LLMNarrativeGuard.generate_executive_narrative(latest_kpis)
    st.info(f"**CFO Executive Commentary:**\n\n{narrative_res['narrative']}")
    gv = narrative_res['guardrail_verification']
    if gv['passed']:
        st.success(f"🛡️ Guardrail Status: PASSED (100% of {gv['extracted_count']} numerical claims verified against SQL metrics)")
    else:
        st.warning(f"🛡️ Guardrail Warning: {len(gv['unverified_numbers'])} claims unverified")
    st.markdown("---")
    st.markdown("### 💬 Ask RAG Assistant (Ground Disclosures & Filings)")
    user_q = st.text_input("Enter question about HCA performance, weather impact, or guidance drivers:", "What drove revenue growth in 2024?")
    if st.button("Query Knowledge Base"):
        rag = RAGEngine()
        rag_res = rag.query(user_q)
        st.write(f"**Answer:** {rag_res['answer']}")
        if rag_res['citations']:
            st.caption(f"Source Citations: {rag_res['citations']}")

# Tab 6: Strategic Recommendations
with tab6:
    st.subheader("Quantified Strategic Recommendations Matrix")
    df_rec = RecommendationImpactEngine.get_recommendations_matrix()
    st.dataframe(df_rec, use_container_width=True)

# Tab 7: EDA Insights
with tab7:
    st.subheader("Exploratory Data Analysis (EDA) Insights")
    st.markdown("#### 1. Key Descriptive Statistics")
    st.dataframe(eda_results['descriptive_stats'], use_container_width=True)
    st.markdown("#### 2. Feature Correlation Matrix")
    corr_matrix = eda_results['correlation_matrix']
    fig_corr = px.imshow(corr_matrix, text_auto=True, color_continuous_scale='RdBu_r',
                         title="Feature Correlation Matrix (HCA Financial & Operational Drivers)",
                         labels=dict(color='Pearson r'))
    fig_corr.update_layout(template='plotly_dark', height=600)
    st.plotly_chart(fig_corr, use_container_width=True)
    st.markdown("#### 3. Quarterly Seasonality")
    seasonality_df = eda_results['seasonality']
    fig_season = px.bar(seasonality_df, x='Quarter', y='revenue_million', color='admissions',
                        title='Average Revenue & Admissions by Calendar Quarter (2016–2025)',
                        labels={'revenue_million': 'Avg Revenue ($M)', 'admissions': 'Avg Admissions'})
    fig_season.update_layout(template='plotly_dark', height=450)
    st.plotly_chart(fig_season, use_container_width=True)
    st.markdown("#### 4. Historical Expense Ratios & Outlier Detection")
    ratios_df = eda_results['ratios_df']
    fig_ratios = go.Figure()
    fig_ratios.add_trace(go.Scatter(x=ratios_df['quarter'], y=ratios_df['ebitda_margin_pct'], mode='lines+markers', name='EBITDA Margin %', line=dict(color='#34D399', width=2)))
    fig_ratios.add_trace(go.Scatter(x=ratios_df['quarter'], y=ratios_df['salaries_pct_revenue'], mode='lines', name='Salaries % of Revenue', line=dict(color='#F87171', width=2, dash='dot')))
    fig_ratios.add_trace(go.Scatter(x=ratios_df['quarter'], y=ratios_df['supplies_pct_revenue'], mode='lines', name='Supplies % of Revenue', line=dict(color='#60A5FA', width=2, dash='dot')))
    fig_ratios.update_layout(template='plotly_dark', height=400, title='Operating Margins & Expense Ratios (2016–2025)',
                              yaxis_title='Percentage (%)', xaxis_title='Quarter')
    st.plotly_chart(fig_ratios, use_container_width=True)
    st.markdown("#### 5. Volume-Price Revenue Decomposition")
    if 'volume_price_decomposition' in eda_results and len(eda_results['volume_price_decomposition']) > 0:
        decomp_df = eda_results['volume_price_decomposition'].tail(12)
        fig_decomp = go.Figure()
        fig_decomp.add_trace(go.Bar(x=decomp_df['quarter'], y=decomp_df['volume_effect_million'], name='Volume Effect ($M)', marker_color='#38BDF8'))
        fig_decomp.add_trace(go.Bar(x=decomp_df['quarter'], y=decomp_df['price_effect_million'], name='Price/Mix Effect ($M)', marker_color='#A855F7'))
        fig_decomp.add_trace(go.Bar(x=decomp_df['quarter'], y=decomp_df['interaction_effect_million'], name='Interaction Effect ($M)', marker_color='#F59E0B'))
        fig_decomp.update_layout(barmode='stack', template='plotly_dark', height=420,
                                  title='YoY Revenue Growth Decomposition: Volume vs Pricing/Mix (Last 12 Quarters)',
                                  yaxis_title='Revenue Change ($M)', xaxis_title='Quarter')
        st.plotly_chart(fig_decomp, use_container_width=True)
        st.caption("Note: Decomposition describes mathematical attribution of YoY revenue change into volume and pricing components. It does not establish causal direction.")
    st.markdown("#### 💡 Deep Dive Insights")
    for insight in eda_results['key_insights']:
        st.info(f"💡 {insight}")

# Tab 8: Limitations & Methodology
with tab8:
    st.subheader("⚠️ Limitations, Assumptions & Methodology Notes")
    st.markdown("""
> This section is required for transparent, honest communication of what this project can and cannot claim.
Every analytical project has boundaries. Understanding these boundaries makes the analysis *more* credible, not less.
""")
    col_l1, col_l2 = st.columns(2)
    with col_l1:
        st.markdown("### 📊 Data Limitations")
        st.warning("**Small sample size**: ~40 quarterly observations (2016-Q1 to 2025-Q4). This increases forecast uncertainty and reduces statistical test power.")
        st.warning("**Public consolidated data only**: No patient-level, hospital-level, or internal budget data. Analysis is management-guidance-versus-analytical-estimate, not internal-budget-versus-actual.")
        st.warning("**No patient PHI**: This project uses only public financial disclosures, not Protected Health Information.")
        st.info("**Structural changes**: Post-COVID operational shifts (contract nursing, supply chain) may reduce the predictive value of pre-2020 historical patterns.")
    with col_l2:
        st.markdown("### 🔬 Methodology Limitations")
        st.warning("**Ljung-Box test power**: With N≈32–40 residuals, the Ljung-Box autocorrelation test has limited statistical power. A p-value above 0.05 does not guarantee perfectly specified model.")
        st.warning("**Scenario estimates**: EBITDA scenario outputs are assumption-based analytical estimates — not forecasts, internal budgets, or guaranteed savings.")
        st.warning("**Sensitivity ≠ probability**: The 2D sensitivity heatmap maps mathematical relationships, not probabilities of outcomes.")
        st.warning("**Correlation ≠ causation**: Volume-price decomposition and correlation analysis describe mathematical associations. They do not prove causal relationships.")
    st.markdown("---")
    st.markdown("### 🤖 Model Selection Rationale")
    st.info("""
**Why classical forecasting? Why not LSTM or XGBoost?**

With only ~40 quarterly observations, deep learning (LSTM, Transformer) and ensemble tree models (XGBoost, Random Forest) face severe overfitting risk:
- LSTM typically requires 500+ observations to generalise reliably.
- XGBoost hyperparameter tuning cannot be validated with fewer than 100 observations without leakage risk.
- Classical models (ETS, ARIMA, SARIMA) were designed for small-sample time series and provide interpretable coefficients.
- The Makridakis M-competitions demonstrate that simple, data-efficient models consistently outperform complex models on short quarterly series.
""")
    st.markdown("### 📋 Key Methodology Summary")
    st.markdown("""
| Component | Methodology | Rationale |
|-----------|-------------|----------|
| Forecasting | Expanding-window 4-fold CV, horizon=4 | Prevents future data leakage |
| Baselines | Lag-1 Naive, Lag-4 Seasonal Naive | Minimum benchmark every model must beat |
| Models | ETS, ARIMA(1,1,1), SARIMA(1,1,1)(1,1,1)₄ | Classical, sample-efficient, interpretable |
| Metrics | MAE, RMSE, MAPE (mean ± std) | Scale-invariant + magnitude-sensitive |
| Leakage prevention | Chronological slicing, independent refitting | Ensures valid out-of-sample estimates |
| Residuals | Ljung-Box (lag=4) + ACF plot | Detects remaining autocorrelation |
| Ratios | Dynamic TTM from last 4 quarters | Avoids stale hardcoded assumptions |
| Scenarios | Assumption-range analysis on 3 cases | Explores directional outcomes, not probabilities |
| Monte Carlo | 1,000 runs from calibrated normal distributions | Estimates full revenue/EBITDA distribution |
""")
    st.markdown("### ⚖️ What This Project Supports vs. Replaces")
    st.success("✅ **Supports**: Informed management discussion, hypothesis generation, pattern identification, analytical benchmarking, scenario planning.")
    st.error("❌ **Does NOT replace**: Internal financial planning, clinical decision-making, investor guidance, regulatory filings, or management judgment.")

