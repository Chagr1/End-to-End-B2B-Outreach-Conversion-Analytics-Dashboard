import streamlit as st
from etl.extract import load_funnel_data, load_conversions_data
from etl.transform import calculate_kpis, get_funnel_data, get_time_series_data, get_industry_performance
from ui.charts import create_funnel_chart, create_time_series, create_industry_bar

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="B2B Analytics Dashboard", page_icon="📊", layout="wide")
st.title("🚀 B2B Outreach & Conversion Analytics")
st.markdown("A comprehensive dashboard tracking automated B2B email campaigns, lead engagement, and conversion metrics.")

# 2. DATA EXTRACTION
# Streamlit cache prevents re-fetching data from MySQL on every button click
@st.cache_data
def load_all_data():
    df_funnel = load_funnel_data()
    df_conversions = load_conversions_data()
    return df_funnel, df_conversions

df_funnel, df_conversions = load_all_data()

# 3. DATA TRANSFORMATION (ETL)
kpis = calculate_kpis(df_funnel, df_conversions)
funnel_df = get_funnel_data(df_funnel, df_conversions)
time_series_df = get_time_series_data(df_funnel)
industry_df = get_industry_performance(df_funnel)

# 4. DASHBOARD UI - TOP ROW (KPI METRICS)
st.markdown("### Key Performance Indicators")
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Emails Sent", f"{kpis['Total Emails Sent']:,}")
col2.metric("Open Rate", f"{kpis['Open Rate (%)']}%")
col3.metric("Click-Through Rate", f"{kpis['Click-Through Rate (%)']}%")
col4.metric("Conversion Rate", f"{kpis['Conversion Rate (%)']}%")
col5.metric("Total Revenue", f"${kpis['Total Revenue ($)']:,}")

st.divider()

# 5. DASHBOARD UI - CHARTS
# First Row of Charts (Funnel and Industry)
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    fig_funnel = create_funnel_chart(funnel_df)
    st.plotly_chart(fig_funnel, use_container_width=True)

with chart_col2:
    fig_industry = create_industry_bar(industry_df)
    st.plotly_chart(fig_industry, use_container_width=True)

st.divider()

# Second Row of Charts (Time Series)
st.markdown("### Engagement Trends")
fig_time_series = create_time_series(time_series_df)
st.plotly_chart(fig_time_series, use_container_width=True)