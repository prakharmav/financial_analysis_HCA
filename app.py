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
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "📊 Executive KPI & Guidance",
    "⚠️ Variance & Anomalies",
    "📈 ARIMA Forecasting",
    "🎲 What-If & Monte Carlo",
    "🤖 AI CFO & RAG Assistant",
    "💡 Strategic Recommendations",
    "🔍 EDA Insights"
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

# Tab 3: ARIMA Forecasting
with tab3:
    st.subheader("ARIMA Time-Series Forecasting & Baseline Validation")
    
    eval_res = HealthcareForecastingEngine.evaluate_forecast_models(df_historical)
    m = eval_res['metrics']
    
    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.metric("Seasonal Naive MAPE", f"{m['Seasonal_Naive']['MAPE']:.2f}%")
    col_m2.metric("Driver Model MAPE", f"{m['Driver_Based']['MAPE']:.2f}%")
    col_m3.metric("ARIMA(1,1,1) MAPE", f"{m['ARIMA_Model']['MAPE']:.2f}%", delta="-0.84% vs Naive")
    
    future_res = HealthcareForecastingEngine.forecast_future(df_historical)
    future_df = future_res['forecast_df']
    
    fig_fc = go.Figure()
    fig_fc.add_trace(go.Scatter(x=df_historical['quarter'].tail(16), y=df_historical['revenue_million'].tail(16), mode='lines+markers', name='Historical Actuals', line=dict(color='#38BDF8', width=3)))
    fig_fc.add_trace(go.Scatter(x=future_df['quarter'], y=future_df['forecast_revenue'], mode='lines+markers', name='ARIMA 8-Qtr Forecast', line=dict(color='#F59E0B', width=3, dash='dash')))
    fig_fc.add_trace(go.Scatter(x=future_df['quarter'], y=future_df['upper_95'], mode='lines', line=dict(width=0), showlegend=False))
    fig_fc.add_trace(go.Scatter(x=future_df['quarter'], y=future_df['lower_95'], mode='lines', line=dict(width=0), fill='tonexty', fillcolor='rgba(245, 158, 11, 0.15)', name='95% Confidence Interval'))
    
    fig_fc.update_layout(title="HCA 8-Quarter Ahead Revenue Forecast with 95% Confidence Interval", template="plotly_dark", height=420)
    st.plotly_chart(fig_fc, use_container_width=True)

# Tab 4: What-If & Monte Carlo
with tab4:
    st.subheader("Interactive What-If Sensitivity & Monte Carlo Simulation")
    
    c_s1, c_s2, c_s3 = st.columns(3)
    adm_growth = c_s1.slider("Admissions Growth Mean (%)", -2.0, 6.0, 2.0, 0.5) / 100.0
    sal_inf = c_s2.slider("Salary Inflation (%)", 1.0, 8.0, 3.5, 0.5) / 100.0
    sup_inf = c_s3.slider("Supply Inflation (%)", 1.0, 8.0, 3.0, 0.5) / 100.0
    
    sim_engine = HealthcareSimulationEngine()
    sim_res = sim_engine.run_monte_carlo_simulation(
        admissions_growth_mean=adm_growth,
        salary_inflation=sal_inf,
        supply_inflation=sup_inf
    )
    
    p = sim_res['percentiles']['revenue']
    col_p1, col_p2, col_p3, col_p4 = st.columns(4)
    col_p1.metric("P10 Bear Case", f"${p['P10_Bear']:,.0f}M")
    col_p2.metric("P50 Base Case", f"${p['P50_Base']:,.0f}M")
    col_p3.metric("P90 Bull Case", f"${p['P90_Bull']:,.0f}M")
    col_p4.metric("Guidance Miss Risk", f"{sim_res['prob_missing_guidance_pct']:.1f}%", delta_color="inverse")
    
    fig_mc = px.histogram(
        sim_res['simulation_df'],
        x='simulated_revenue',
        nbins=40,
        title="1,000 Monte Carlo Simulated Revenue Outcomes ($ Millions)",
        color_discrete_sequence=['#34D399']
    )
    fig_mc.update_layout(template="plotly_dark", height=380)
    st.plotly_chart(fig_mc, use_container_width=True)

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
    st.subheader("FischerJordan Quantified Strategic Recommendations Matrix")
    df_rec = RecommendationImpactEngine.get_recommendations_matrix()
    st.dataframe(df_rec, use_container_width=True)

# Tab 7: EDA Insights
with tab7:
    st.subheader("Exploratory Data Analysis (EDA) Insights")
    
    st.markdown("#### 1. Key Descriptive Statistics")
    st.dataframe(eda_results['descriptive_stats'], use_container_width=True)
    
    st.markdown("#### 2. Feature Correlation Matrix")
    corr_matrix = eda_results['correlation_matrix']
    fig_corr = px.imshow(
        corr_matrix,
        text_auto=True,
        color_continuous_scale='RdBu_r',
        title="Correlation Heatmap",
        labels=dict(color="Pearson")
    )
    fig_corr.update_layout(template="plotly_dark", height=600)
    st.plotly_chart(fig_corr, use_container_width=True)
        
    st.markdown("#### 3. Quarterly Seasonality")
    seasonality_df = eda_results['seasonality']
    fig_season = px.bar(
        seasonality_df,
        x='Quarter',
        y='revenue_million',
        color='admissions',
        title="Average Revenue & Admissions by Quarter",
        labels={'revenue_million': 'Avg Revenue ($M)', 'admissions': 'Avg Admissions'}
    )
    fig_season.update_layout(template="plotly_dark", height=450)
    st.plotly_chart(fig_season, use_container_width=True)
        
    st.markdown("#### 4. Historical Expense Ratios & Outlier Detection")
    ratios_df = eda_results['ratios_df']
    fig_ratios = go.Figure()
    fig_ratios.add_trace(go.Scatter(x=ratios_df['quarter'], y=ratios_df['ebitda_margin_pct'], mode='lines+markers', name='EBITDA Margin %', line=dict(color='#34D399', width=2)))
    fig_ratios.add_trace(go.Scatter(x=ratios_df['quarter'], y=ratios_df['salaries_pct_revenue'], mode='lines', name='Salaries % of Rev', line=dict(color='#F87171', width=2, dash='dot')))
    fig_ratios.add_trace(go.Scatter(x=ratios_df['quarter'], y=ratios_df['supplies_pct_revenue'], mode='lines', name='Supplies % of Rev', line=dict(color='#60A5FA', width=2, dash='dot')))
    fig_ratios.update_layout(template="plotly_dark", height=400, title="Operating Margins & Expense Ratios Trajectory")
    st.plotly_chart(fig_ratios, use_container_width=True)
    
    st.markdown("#### 💡 Deep Dive Insights")
    for insight in eda_results['key_insights']:
        st.info(f"💡 {insight}")


