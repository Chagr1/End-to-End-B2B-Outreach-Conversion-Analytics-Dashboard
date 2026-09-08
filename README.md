<img width="1847" height="513" alt="Ekran görüntüsü 2026-08-13 125836" src="https://github.com/user-attachments/assets/594b451b-4a67-4d83-85be-7116b1819429" />
<img width="1913" height="793" alt="Ekran görüntüsü 2026-08-13 125831" src="https://github.com/user-attachments/assets/fa6b4b6a-411c-431f-9480-3cdb0aa7ad31" />
# 🚀 End-to-End B2B Outreach & Conversion Analytics Dashboard
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)]((https://end-to-end-b2b-outreach-conversion-analytics-dashboard-pbb9cv8.streamlit.app/))

## 📌 Project Overview
I developed a comprehensive, production-ready Data Analytics Dashboard designed to track, analyze, and visualize the performance of automated B2B email campaigns, lead engagement, and funnel conversion metrics over a 6-month timeline.

## 🧠 Data Engineering & ETL Architecture
To demonstrate advanced analytical capabilities without exposing sensitive client data, I built a custom **Python mock-data generator**:
* **Faker & SQLAlchemy:** Algorithmically simulated 10,000+ realistic B2B interactions.
* **Logical Funnel Integrity:** Engineered the database to follow strict business logic (e.g., a lead cannot generate a 'click' event unless they have mathematically logged an 'open' event).
* **MySQL Database:** Designed a relational schema handling Campaigns, Leads, Email Logs, and Conversions.
* **Pandas Pipeline:** Extracted data via SQL joins and performed complex aggregations to calculate KPIs (Open Rates, CTR, Revenue).

## 📊 Dashboard Features (Streamlit & Plotly)
* **KPI Metric Cards:** Real-time calculation of total emails sent, conversion rates, and total revenue.
* **Interactive Funnel Drop-off:** Visualizing the exact conversion pipeline from 'Sent' down to 'Converted'.
* **Time-Series Analysis:** Daily engagement trends tracking interactions over time.
* **Industry Sector Breakdown:** Bar chart analysis revealing the most responsive B2B sectors.

## 🛠️ Tech Stack
**Python** | **Pandas** | **Streamlit** | **Plotly** | **MySQL** | **SQLAlchemy** | **Data Engineering**

## ⚙️ How to Run Locally
1. Install dependencies:
`pip install pandas sqlalchemy pymysql faker streamlit plotly`
2. Run the application:
`streamlit run main.py`
