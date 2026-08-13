import plotly.graph_objects as go
import plotly.express as px


def create_funnel_chart(funnel_df):
    """
    Generates an interactive Plotly Funnel Chart showing the drop-off rates
    from 'Sent' down to 'Converted'.
    """
    fig = go.Figure(go.Funnel(
        y=funnel_df["Stage"],
        x=funnel_df["Count"],
        textinfo="value+percent initial",
        marker={"color": ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]}
    ))
    fig.update_layout(
        title="B2B Outreach Funnel Drop-off",
        margin=dict(l=20, r=20, t=40, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )
    return fig


def create_time_series(daily_df):
    """
    Generates a dynamic line chart displaying campaign engagement over time.
    """
    fig = px.line(
        daily_df, x="date", y=["sent", "opened", "replied"],
        title="Campaign Engagement Over Time (Daily Trends)",
        labels={"value": "Interaction Count", "date": "Date", "variable": "Action Type"},
        color_discrete_sequence=["#1f77b4", "#2ca02c", "#d62728"]
    )
    fig.update_layout(
        xaxis_title="Timeline",
        yaxis_title="Volume",
        hovermode="x unified"
    )
    return fig


def create_industry_bar(industry_df):
    """
    Generates a bar chart showing the reply rate breakdown by B2B industry.
    """
    # Sort values for a better visual waterfall effect
    industry_df = industry_df.sort_values(by="Reply Rate (%)", ascending=False)

    fig = px.bar(
        industry_df, x="industry", y="Reply Rate (%)",
        title="Reply Rates by Industry Sector",
        color="Reply Rate (%)",
        color_continuous_scale="Blues",
        text="Reply Rate (%)"
    )
    fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
    fig.update_layout(xaxis_title="Industry", yaxis_title="Reply Rate (%)")
    return fig