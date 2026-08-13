import pandas as pd


def calculate_kpis(df_funnel, df_conversions):
    """
    Calculates the Key Performance Indicators (KPIs) to be displayed
    at the top of the dashboard.
    """
    total_sent = len(df_funnel[df_funnel['action'] == 'sent'])
    total_opened = len(df_funnel[df_funnel['action'] == 'opened'])
    total_clicked = len(df_funnel[df_funnel['action'] == 'clicked'])
    total_replied = len(df_funnel[df_funnel['action'] == 'replied'])
    total_conversions = len(df_conversions)
    total_revenue = df_conversions['amount'].sum() if not df_conversions.empty else 0.0

    # Calculating Percentage Rates (Preventing division by zero errors)
    open_rate = (total_opened / total_sent * 100) if total_sent > 0 else 0
    ctr = (total_clicked / total_opened * 100) if total_opened > 0 else 0
    conversion_rate = (total_conversions / total_replied * 100) if total_replied > 0 else 0

    return {
        "Total Emails Sent": total_sent,
        "Open Rate (%)": round(open_rate, 2),
        "Click-Through Rate (%)": round(ctr, 2),
        "Total Conversions": total_conversions,
        "Total Revenue ($)": round(total_revenue, 2),
        "Conversion Rate (%)": round(conversion_rate, 2)
    }


def get_funnel_data(df_funnel, df_conversions):
    """
    Orders and structures data according to funnel stages
    to be directly passed into a Plotly Funnel Chart.
    """
    stages = df_funnel['action'].value_counts().to_dict()

    funnel_df = pd.DataFrame({
        "Stage": ["Sent", "Opened", "Clicked", "Replied", "Converted"],
        "Count": [
            stages.get('sent', 0),
            stages.get('opened', 0),
            stages.get('clicked', 0),
            stages.get('replied', 0),
            len(df_conversions)
        ]
    })
    return funnel_df


def get_time_series_data(df_funnel):
    """
    Groups interaction data by day to generate daily trends
    for the time series line chart.
    """
    # Truncating the Timestamp to only include the 'Date'
    df_funnel['date'] = pd.to_datetime(df_funnel['timestamp']).dt.date

    # Grouping by date and action to create a Pivot table
    daily_trends = df_funnel.groupby(['date', 'action']).size().unstack(fill_value=0).reset_index()
    return daily_trends


def get_industry_performance(df_funnel):
    """
    Calculates the interaction success rates based on the industry sector
    for Heatmap or Bar Chart visualizations.
    """
    industry_pivot = df_funnel.pivot_table(index='industry', columns='action', aggfunc='size', fill_value=0)

    # Calculate reply rates for relevant industries
    if 'sent' in industry_pivot.columns and 'replied' in industry_pivot.columns:
        industry_pivot['Reply Rate (%)'] = round((industry_pivot['replied'] / industry_pivot['sent']) * 100, 2)

    return industry_pivot.reset_index()