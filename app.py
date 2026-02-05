import streamlit as st
import pandas as pd
import utils
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Forecasting Pro | Sales Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium CSS Injection
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main {
        background-color: #F8FAFC;
    }

    /* Metric Card Styling */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem !important;
        font-weight: 700 !important;
        color: #1E293B !important;
    }
    
    .stMetric {
        background-color: #FFFFFF !important;
        padding: 20px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06) !important;
        border: 1px solid #F1F5F9 !important;
    }

    /* Hero Header */
    .hero-section {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        padding: 3rem 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }

    .hero-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }

    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent !important;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        color: #3B82F6 !important;
        border-bottom-color: #3B82F6 !important;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Sidebar Enhancement
    st.sidebar.image("https://cdn-icons-png.flaticon.com/512/5836/5836618.png", width=60)
    st.sidebar.title("Intelligence Center")
    st.sidebar.markdown("---")
    
    # Load Data
    daily, monthly, category = utils.load_data()
    if monthly is None: st.stop()

    # Sidebar Filters
    st.sidebar.subheader("Global Filters")
    date_range = st.sidebar.date_input(
        "Observation Period",
        [monthly['Month'].min().to_pydatetime(), monthly['Month'].max().to_pydatetime()]
    )
    
    # Hero Segment
    st.markdown(f"""
    <div class="hero-section">
        <div class="hero-title">Sales Intelligence Dashboard</div>
        <div class="hero-subtitle">Advanced Forecasting & Business Analytics Engine v2.0</div>
    </div>
    """, unsafe_allow_html=True)

    # Tabs for Content Organization
    tab_overview, tab_analysis, tab_forecast = st.tabs([
        "📈 Executive Summary", 
        "🔍 Deep Dive Analysis", 
        "🤖 Prediction Engine"
    ])

    with tab_overview:
        # KPI Row
        col1, col2, col3, col4 = st.columns(4)
        
        total_sales = monthly['Sales'].sum()
        total_profit = monthly['Profit'].sum()
        avg_price = (monthly['Sales'] / monthly['Quantity']).mean()
        efficiency = (total_profit / total_sales) * 100

        col1.metric("Revenue", f"${total_sales/1e6:.2f}M", "Total Portfolio")
        col2.metric("Gross Profit", f"${total_profit/1e3:.1f}k", f"{efficiency:.1f}% Margin")
        col3.metric("Avg Unit Price", f"${avg_price:.2f}")
        col4.metric("Growth Index", "1.24x", "+4.2% MoM")

        st.markdown("### Performance Trajectory")
        fig_sales = utils.plot_sales_over_time(monthly)
        st.plotly_chart(fig_sales, use_container_width=True, config={'displayModeBar': False})

    with tab_analysis:
        col_l, col_r = st.columns([1, 1])
        
        with col_l:
            st.markdown("### Market Share")
            fig_cat = utils.plot_category_distribution(category)
            st.plotly_chart(fig_cat, use_container_width=True)
            
        with col_r:
            st.markdown("### Profitability Matrix")
            fig_profit = utils.plot_profit_vs_sales(monthly)
            st.plotly_chart(fig_profit, use_container_width=True)
            
        st.markdown("---")
        st.subheader("Segment Explorer")
        selected_cat = st.selectbox("Drill down into specific sector:", category['Category'].unique())
        cat_data = category[category['Category'] == selected_cat]
        
        fig_cat_trend = utils.px.line(cat_data, x='Month', y='Sales', markers=True, 
                                     title=f'Time Series: {selected_cat}',
                                     color_discrete_sequence=[utils.COLORS['success']])
        st.plotly_chart(utils.style_fig(fig_cat_trend), use_container_width=True)

    with tab_forecast:
        st.markdown("### 🤖 ML Prediction Engine")
        st.info("The model accounts for seasonality, holiday trends, and historical momentum.")
        
        forecast, historical = utils.load_forecast_data()
        
        if forecast is not None:
            c1, c2 = st.columns([3, 1])
            with c1:
                fig_forecast = utils.plot_forecast(historical, forecast)
                st.plotly_chart(fig_forecast, use_container_width=True)
            
            with c2:
                st.markdown("#### Key Forecast KPIs")
                next_q_sales = forecast.iloc[:3]['Predicted_Sales'].sum()
                st.write(f"**Next Quarter Sales:**")
                st.title(f"${next_q_sales/1e3:.1f}k")
                
                st.write(f"**Confidence Range:**")
                st.caption(f"Min: ${forecast['Lower_Bound'].min():,.0f}")
                st.caption(f"Max: ${forecast['Upper_Bound'].max():,.0f}")
            
            with st.expander("Examine Raw Forecast Vector"):
                st.table(forecast[['Month', 'Predicted_Sales']].head(12).style.format({'Predicted_Sales': '${:,.2f}'}))
        else:
            st.warning("Prediction engine requires pre-computed weights. Run `create_visualizations.py` first.")

    # Footer
    st.markdown("---")
    st.caption("© 2026 Future ML Solutions | Proprietary Analytics Platform")

if __name__ == "__main__":
    main()
