import pandas as pd
import streamlit as st
from etl.extract import load_funnel_data, load_conversions_data
from etl.transform import calculate_kpis, get_funnel_data, get_time_series_data, get_industry_performance
from ui.charts import create_funnel_chart, create_time_series, create_industry_bar

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="B2B Analytics Dashboard", page_icon="📊", layout="wide")
st.title("🚀 B2B Outreach & Conversion Analytics")
st.markdown("A comprehensive dashboard tracking automated B2B email campaigns, lead engagement, and conversion metrics.")

# 2. DATA EXTRACTION
@st.cache_data
def load_all_data():
    df_funnel = load_funnel_data()
    df_conversions = load_conversions_data()
    
    # Ensure datetime format for filtering
    df_funnel['timestamp'] = pd.to_datetime(df_funnel['timestamp'])
    df_conversions['conversion_date'] = pd.to_datetime(df_conversions['conversion_date'])
    return df_funnel, df_conversions

df_funnel, df_conversions = load_all_data()

# ==========================================
# SIDEBAR FILTERS
# ==========================================
st.sidebar.header("🎯 Dashboard Filters")

# Date Filter
min_date = df_funnel['timestamp'].min().date()
max_date = df_funnel['timestamp'].max().date()
start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=[min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# Industry Filter
industries = df_funnel['industry'].unique().tolist()
selected_industries = st.sidebar.multiselect("Select Industry", options=industries, default=industries)

# Campaign Type Filter
campaign_types = df_funnel['campaign_type'].unique().tolist()
selected_campaigns = st.sidebar.multiselect("Select Campaign Type", options=campaign_types, default=campaign_types)

# ==========================================
# APPLY FILTERS TO DATA
# ==========================================
# Filter funnel data
funnel_mask = (
    (df_funnel['timestamp'].dt.date >= start_date) &
    (df_funnel['timestamp'].dt.date <= end_date) &
    (df_funnel['industry'].isin(selected_industries)) &
    (df_funnel['campaign_type'].isin(selected_campaigns))
)
filtered_df_funnel = df_funnel[funnel_mask]

# Filter conversion data
# Note: campaign_type is not in the conversion table, only campaign_name.
# Filtering by industry and date.
conv_mask = (
    (df_conversions['conversion_date'].dt.date >= start_date) &
    (df_conversions['conversion_date'].dt.date <= end_date) &
    (df_conversions['industry'].isin(selected_industries))
)
filtered_df_conversions = df_conversions[conv_mask]

# ==========================================
# CSV EXPORT SECTION
# ==========================================
st.sidebar.markdown("---") # Adds a divider line
st.sidebar.subheader("📥 Download Data")

# Cache the conversion process for performance
@st.cache_data
def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')

# Convert filtered data to CSV format
csv_funnel = convert_df_to_csv(filtered_df_funnel)
csv_conversions = convert_df_to_csv(filtered_df_conversions)

# 1. Button: Download Funnel (Interaction) Data
st.sidebar.download_button(
    label="Download Funnel Data (CSV)",
    data=csv_funnel,
    file_name='b2b_funnel_data.csv',
    mime='text/csv',
)

# 2. Button: Download Conversion (Sales) Data
st.sidebar.download_button(
    label="Download Conversion Data (CSV)",
    data=csv_conversions,
    file_name='b2b_conversion_data.csv',
    mime='text/csv',
)

# 3. DATA TRANSFORMATION (ETL) - WITH FILTERED DATA
kpis = calculate_kpis(filtered_df_funnel, filtered_df_conversions)
funnel_df = get_funnel_data(filtered_df_funnel, filtered_df_conversions)
time_series_df = get_time_series_data(filtered_df_funnel)
industry_df = get_industry_performance(filtered_df_funnel)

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
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    fig_funnel = create_funnel_chart(funnel_df)
    st.plotly_chart(fig_funnel, use_container_width=True)

with chart_col2:
    fig_industry = create_industry_bar(industry_df)
    st.plotly_chart(fig_industry, use_container_width=True)

st.divider()

st.markdown("### Engagement Trends")
fig_time_series = create_time_series(time_series_df)
st.plotly_chart(fig_time_series, use_container_width=True)
