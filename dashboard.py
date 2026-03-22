import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from dateutil.relativedelta import relativedelta

# --- Page Config ---
st.set_page_config(page_title="Sales Forecasting Dashboard", layout="wide")

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv('superstore.csv')
    # Use standard date parsing with dayfirst=False for US formats
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

try:
    df = load_data()
    
    # --- Sidebar ---
    st.sidebar.title("Forecasting Settings")
    forecast_months = st.sidebar.slider("Forecast Horizon (Months)", 1, 24, 12)
    
    # --- Data Processing ---
    monthly_sales = df.resample('MS', on='Order Date')['Sales'].sum().reset_index()
    monthly_sales['MonthIndex'] = range(len(monthly_sales))
    
    # Trend Calculation (Simple Linear Regression)
    X = monthly_sales['MonthIndex'].values
    y = monthly_sales['Sales'].values
    coeffs = np.polyfit(X, y, 1)
    trend_poly = np.poly1d(coeffs)
    
    # Seasonality Calculation
    monthly_sales['Trend'] = trend_poly(X)
    monthly_sales['SeasonalRatio'] = monthly_sales['Sales'] / monthly_sales['Trend']
    monthly_sales['MonthOfYear'] = monthly_sales['Order Date'].dt.month
    
    seasonal_indices = monthly_sales.groupby('MonthOfYear')['SeasonalRatio'].mean()
    
    # --- Forecasting ---
    last_date = monthly_sales['Order Date'].max()
    forecast_dates = [last_date + relativedelta(months=i) for i in range(1, forecast_months + 1)]
    forecast_indices = range(len(monthly_sales), len(monthly_sales) + forecast_months)
    
    forecast_trends = trend_poly(forecast_indices)
    forecast_seasonality = [seasonal_indices[date.month] for date in forecast_dates]
    forecast_sales = forecast_trends * forecast_seasonality
    
    forecast_df = pd.DataFrame({
        'Order Date': forecast_dates,
        'Sales': forecast_sales,
        'Type': 'Forecast'
    })
    
    historical_df = monthly_sales[['Order Date', 'Sales']].copy()
    historical_df['Type'] = 'Historical'
    
    full_df = pd.concat([historical_df, forecast_df])
    
    # --- Dashboard Layout ---
    st.title("🚀 Sales Forecasting System")
    st.markdown("Analyze historical trends and predict future demand with seasonality adjustment.")
    
    col1, col2, col3, col4 = st.columns(4)
    
    avg_sales = monthly_sales['Sales'].mean()
    growth_rate = (coeffs[0] * 12 / avg_sales) * 100
    next_month = forecast_sales[0]
    peak_month_idx = seasonal_indices.idxmax()
    peak_month_name = datetime(2000, peak_month_idx, 1).strftime('%B')
    
    col1.metric("Avg Monthly Sales", f"${avg_sales:,.0f}")
    col2.metric("Annual Trend Growth", f"{growth_rate:.1f}%")
    col3.metric("Next Month Forecast", f"${next_month:,.0f}")
    col4.metric("Peak Season", peak_month_name)
    
    # --- Visualization ---
    st.subheader("Sales Trend & Forecast")
    fig = px.line(full_df, x='Order Date', y='Sales', color='Type', 
                line_dash='Type', color_discrete_map={'Historical': '#2563eb', 'Forecast': '#10b981'},
                labels={'Order Date': 'Month', 'Sales': 'Total Sales ($)'},
                template="plotly_white")
    
    fig.update_layout(hovermode="x unified", legend={'orientation': "h", 'yanchor': "bottom", 'y': 1.02, 'xanchor': "right", 'x': 1})
    st.plotly_chart(fig, use_container_width=True)
    
    # --- Additional Insights ---
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("Seasonality Analysis")
        seasonal_df = pd.DataFrame({
            'Month': [datetime(2000, i, 1).strftime('%b') for i in range(1, 13)],
            'Index': seasonal_indices.values
        })
        fig_seasonal = px.bar(seasonal_df, x='Month', y='Index', 
                            title="Average Seasonal Strength by Month",
                            color='Index', color_continuous_scale='Blues')
        st.plotly_chart(fig_seasonal, use_container_width=True)
        
    with col_right:
        st.subheader("Raw Data Summary")
        st.dataframe(full_df.sort_values('Order Date', ascending=False), height=400)

except FileNotFoundError:
    st.error("Error: `superstore.csv` not found. Please ensure the dataset exists in the same directory.")
except Exception as e:
    st.error(f"An unexpected error occurred: {e}")
