import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Custom Color Palette
COLORS = {
    'primary': '#3B82F6',
    'secondary': '#64748B',
    'success': '#10B981',
    'warning': '#F59E0B',
    'danger': '#EF4444',
    'background': 'rgba(0,0,0,0)'
}

@st.cache_data
def load_data():
    """Load and process the sales data."""
    try:
        daily = pd.read_csv('data/daily_sales.csv', parse_dates=['Order Date'])
        monthly = pd.read_csv('data/monthly_sales.csv', parse_dates=['Month'])
        category = pd.read_csv('data/category_monthly.csv', parse_dates=['Month'])
        
        monthly['Month'] = pd.to_datetime(monthly['Month'])
        category['Month'] = pd.to_datetime(category['Month'])
        
        return daily, monthly, category
    except FileNotFoundError:
        st.error("Data files not found. Please run the data preparation scripts first.")
        return None, None, None

@st.cache_data
def load_forecast_data():
    """Load the pre-computed forecast data."""
    try:
        forecast = pd.read_csv('results/future_forecast.csv', parse_dates=['Month'])
        historical = pd.read_csv('data/monthly_sales.csv', parse_dates=['Month'])
        return forecast, historical
    except FileNotFoundError:
        return None, None

def style_fig(fig):
    """Apply consistent styling to Plotly figures."""
    fig.update_layout(
        paper_bgcolor=COLORS['background'],
        plot_bgcolor=COLORS['background'],
        font=dict(family="Inter, sans-serif", size=12, color="#475569"),
        margin=dict(l=40, r=40, t=60, b=40),
        hovermode='x unified',
        hoverlabel=dict(bgcolor="white", font_size=12, font_family="Inter"),
        showlegend=True
    )
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#E2E8F0', zeroline=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#E2E8F0', zeroline=False)
    return fig

def plot_sales_over_time(monthly_df):
    """Create polished interactive sales trend."""
    fig = px.area(monthly_df, x='Month', y='Sales', 
                  title='Monthly Sales Growth',
                  color_discrete_sequence=[COLORS['primary']])
    
    fig.update_traces(fillcolor='rgba(59, 130, 246, 0.1)', line_width=3)
    
    # Add Range Selector
    fig.update_xaxes(
        rangeselector=dict(
            buttons=list([
                dict(count=6, label="6m", step="month", stepmode="backward"),
                dict(count=1, label="1y", step="year", stepmode="backward"),
                dict(step="all")
            ])
        )
    )
    return style_fig(fig)

def plot_category_distribution(category_df):
    """Create refined category distribution chart."""
    cat_total = category_df.groupby('Category')['Sales'].sum().reset_index()
    fig = px.sunburst(category_df, path=['Category'], values='Sales',
                     title='Market Share by Category',
                     color_discrete_sequence=px.colors.qualitative.Plotly)
    
    fig.update_layout(margin=dict(l=0, r=0, t=40, b=0))
    return style_fig(fig)

def plot_profit_vs_sales(monthly_df):
    """Enhanced Scatter plot of Profit vs Sales."""
    fig = px.scatter(monthly_df, x='Sales', y='Profit', 
                     size='Order_Count', color='Profit',
                     title='Efficiency Analysis (Profit vs Sales)',
                     hover_data=['Month'],
                     color_continuous_scale='RdYlGn',
                     trendline="ols")
    
    fig.update_traces(marker=dict(line=dict(width=1, color='DarkSlateGrey')))
    return style_fig(fig)

def plot_forecast(historical, forecast):
    """High-fidelity forecast visualization."""
    fig = go.Figure()
    
    # Historical
    fig.add_trace(go.Scatter(
        x=historical['Month'], y=historical['Sales'],
        name='Historical Data',
        line=dict(color=COLORS['secondary'], width=2),
        mode='lines'
    ))
    
    # Forecast
    fig.add_trace(go.Scatter(
        x=forecast['Month'], y=forecast['Predicted_Sales'],
        name='Future Prediction',
        line=dict(color=COLORS['primary'], width=4),
        mode='lines+markers'
    ))
    
    # Confidence Interval
    fig.add_trace(go.Scatter(
        x=pd.concat([forecast['Month'], forecast['Month'][::-1]]),
        y=pd.concat([forecast['Upper_Bound'], forecast['Lower_Bound'][::-1]]),
        fill='toself',
        fillcolor='rgba(59, 130, 246, 0.1)',
        line=dict(color='rgba(255,255,255,0)'),
        hoverinfo="skip",
        showlegend=False
    ))
    
    fig.update_layout(title="Prophet Forecast Engine")
    return style_fig(fig)
