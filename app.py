"""
Customer Segmentation & Churn Analytics — European Retail Banking
Entry point: page config, layout wiring, tab structure.
Analytics live in utils/; visuals in components/; tokens in styles/.
"""

import os
import streamlit as st

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from styles.theme import inject_css, TEAL
from utils.data_loader import load_raw_data, DataLoadError
from utils.transformations import add_all_segments
from components.filters import render_sidebar_filters
from components.kpi_cards import render_kpi_section
from components import charts

DATA_PATH = os.environ.get("DATA_PATH", "European_Bank.csv")

st.set_page_config(
    page_title="Customer Segmentation & Churn Analytics",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ── Data ──────────────────────────────────────────────────────────────
try:
    raw_df = load_raw_data(DATA_PATH)
except DataLoadError as exc:
    st.error(str(exc))
    st.stop()

df = add_all_segments(raw_df)

# ── Sidebar ───────────────────────────────────────────────────────────
filtered = render_sidebar_filters(df)

# ── Header ────────────────────────────────────────────────────────────
col_title, col_badge = st.columns([6, 1])
with col_title:
    st.markdown(
        '<div class="page-title">Customer Segmentation &amp; Churn Analytics</div>'
        '<div class="page-subtitle">European Retail Banking &nbsp;·&nbsp; '
        'France, Germany, Spain &nbsp;·&nbsp; 10,000 customers</div>',
        unsafe_allow_html=True,
    )
with col_badge:
    st.markdown(
        f'<div style="text-align:right; padding-top:0.5rem;">'
        f'<span class="page-badge">Live Dashboard</span></div>',
        unsafe_allow_html=True,
    )
st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── KPIs ──────────────────────────────────────────────────────────────
render_kpi_section(filtered)
st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "Overall Summary", "Geography", "Age & Tenure", "High-Value Customers"
])

# ── Tab 1 ─────────────────────────────────────────────────────────────
with tab1:
    c1, c2 = st.columns([1, 1.3])
    with c1:
        charts._card("Churn vs. Retained",
                     "Share of exited customers in the current selection")
        charts.churn_split_donut(filtered)
        charts._end()
    with c2:
        charts._card("Churn Rate by Number of Products",
                     "Customers holding 3+ products show sharply higher attrition")
        charts.churn_by_products(filtered)
        charts._end()

    c3, c4 = st.columns(2)
    with c3:
        charts._card("Active vs. Inactive Member Churn",
                     "Disengagement is a leading indicator of churn risk")
        charts.churn_by_activity(filtered)
        charts._end()
    with c4:
        charts._card("Churn by Credit Score Band",
                     "Creditworthiness shows only a weak relationship with attrition")
        charts.churn_by_credit_band(filtered)
        charts._end()

# ── Tab 2 ─────────────────────────────────────────────────────────────
with tab2:
    c1, c2 = st.columns([1.2, 1])
    with c1:
        charts._card("Churn Rate by Country",
                     "Germany churns at roughly 2× the France and Spain rate")
        charts.churn_by_geography(filtered)
        charts._end()
    with c2:
        charts._card("Customer Volume by Country",
                     "Distribution of the customer base across the three markets")
        charts.geography_volume(filtered)
        charts._end()

    c3, c4 = st.columns(2)
    with c3:
        charts._card("Geography × Gender",
                     "Churn rate (%) — warmer colours signal higher risk")
        charts.geo_gender_heatmap(filtered)
        charts._end()
    with c4:
        charts._card("Geography × Age Band",
                     "Germany, 46-60 is the single highest-risk segment at 67.3%")
        charts.geo_age_heatmap(filtered)
        charts._end()

# ── Tab 3 ─────────────────────────────────────────────────────────────
with tab3:
    c1, c2 = st.columns(2)
    with c1:
        charts._card("Churn by Age Band",
                     "The 46-60 band spikes sharply — a consistent pre-retirement signal")
        charts.churn_by_age_band(filtered)
        charts._end()
    with c2:
        charts._card("Churn by Tenure Group",
                     "Newer customers are more likely to exit than long-term relationships")
        charts.churn_by_tenure_band(filtered)
        charts._end()

    charts._card("Age Distribution — Churned vs. Retained",
                 "Overlap shows where the at-risk population is largest")
    charts.age_distribution(filtered)
    charts._end()

    charts._card("Tenure × Age Segment — Churn Concentration",
                 "Bubble size = number of customers; colour intensity = churn rate")
    charts.tenure_age_bubble(filtered)
    charts._end()

# ── Tab 4 ─────────────────────────────────────────────────────────────
with tab4:
    st.markdown(
        "<p style='font-size:0.84rem; color:#111827; margin:0 0 1rem 0;'>"
        "High-value customers are defined as the top 25% of the full dataset "
        "by account balance or estimated salary — not both required.</p>",
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        charts._card("High-Value vs. Standard Churn",
                     "Premium relationships carry a higher-than-average exit rate")
        charts.high_value_comparison(filtered)
        charts._end()
    with c2:
        charts._card("Churn Rate by Balance Segment",
                     "High-balance customers carry the most revenue risk when they leave")
        charts.churn_by_balance_band(filtered)
        charts._end()

    charts._card("Balance vs. Estimated Salary — Churned Highlighted",
                 "Orange points are customers who have exited; teal are retained")
    charts.balance_salary_scatter(filtered)
    charts._end()

    charts._card("Customer Drill-Down", "Sorted by account balance — highest value first")
    if filtered.empty:
        st.info("No data found for the selected filters.")
    else:
        st.dataframe(
            filtered[[
                "CustomerId","Geography","Gender","Age","Tenure","Balance",
                "NumOfProducts","IsActiveMember","EstimatedSalary","HighValue","ChurnLabel",
            ]].sort_values("Balance", ascending=False),
            use_container_width=True, height=340,
        )
    charts._end()

st.markdown(
    "<p style='font-size:0.76rem; color:#111827; text-align:center; margin-top:2rem;'>"
    "Dataset: 10,000 customer records · France, Germany, Spain · Unified Mentor Capstone</p>",
    unsafe_allow_html=True,
)
