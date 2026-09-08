import os
import pandas as pd
from sqlalchemy import create_engine

# MySQL Connection (Replace 'password' with your actual MySQL password)
DB_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:password@localhost/b2b_analytics")
engine = create_engine(DB_URL)

def load_funnel_data():
    """
    Extracts and joins all email interactions, campaigns, and lead industries
    from the MySQL database into a single Pandas DataFrame.
    """
    query = """
    SELECT 
        el.id as log_id,
        el.action,
        el.timestamp,
        c.name as campaign_name,
        c.type as campaign_type,
        l.industry,
        l.company
    FROM email_logs el
    JOIN campaigns c ON el.campaign_id = c.id
    JOIN leads l ON el.lead_id = l.id
    """
    return pd.read_sql(query, engine)

def load_conversions_data():
    """
    Extracts successful conversions and generated revenue metrics,
    joined with campaign and lead data.
    """
    query = """
    SELECT 
        cv.id as conversion_id,
        cv.amount,
        cv.conversion_date,
        c.name as campaign_name,
        l.industry
    FROM conversions cv
    JOIN campaigns c ON cv.campaign_id = c.id
    JOIN leads l ON cv.lead_id = l.id
    """
    return pd.read_sql(query, engine)

if __name__ == "__main__":
    # Small check to test the extraction logic
    df = load_funnel_data()
    print(f"[+] Successfully extracted log count: {len(df)}")
    print(df.head())
