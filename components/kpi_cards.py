"""
KPI cards with per-metric accent colours.

Each card gets a coloured top-border strip so the colour carries meaning
(teal = volume/scale, orange = risk/loss, gold = rate, aqua = engagement)
rather than just being decorative. Values are large and prominent;
supporting text is smaller and secondary.
"""

import streamlit as st
from utils.formatters import format_percent, format_currency
from utils.transformations import safe_churn_rate, safe_share
from styles.theme import TEAL, ORANGE, GOLD, AQUA, SAGE


def _kpi(label, value, sub, accent):
    st.markdown(f"""
    <div class="kpi-wrap">
        <div class="kpi-accent" style="background:{accent};"></div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-val">{value}</div>
        <div class="kpi-sub">{sub}</div>
    </div>""", unsafe_allow_html=True)


def render_kpi_section(df):
    if df.empty:
        st.info("No customers match the current filter selection.")
        return

    total        = len(df)
    churned      = int(df["Exited"].sum())
    retained     = total - churned
    churn_rate   = safe_churn_rate(df)

    hv           = df[df["HighValue"] == "High-Value"]
    hv_churn     = safe_churn_rate(hv)
    hv_churned   = int(hv["Exited"].sum())

    inactive     = df[df["IsActiveMember"] == 0]
    active       = df[df["IsActiveMember"] == 1]
    inactive_cr  = safe_churn_rate(inactive)
    active_cr    = safe_churn_rate(active)

    cb           = df.loc[df["Exited"] == 1, "Balance"].sum()
    tb           = df["Balance"].sum()
    bal_risk     = safe_share(cb, tb)

    geo_cr       = df.groupby("Geography")["Exited"].mean()
    top_geo      = geo_cr.idxmax() if not geo_cr.empty else "N/A"
    top_geo_v    = geo_cr.max()    if not geo_cr.empty else 0.0

    # Row 1 — four primary KPIs
    c1, c2, c3, c4 = st.columns([1.4, 1, 1, 1])
    with c1:
        _kpi("Overall Churn Rate", format_percent(churn_rate),
             f"{churned:,} exited · {retained:,} retained · {total:,} total", GOLD)
    with c2:
        _kpi("Balance at Risk", format_currency(cb),
             f"{format_percent(bal_risk)} of total balance ({format_currency(tb)})", ORANGE)
    with c3:
        _kpi("High-Value Churn", format_percent(hv_churn),
             f"{hv_churned:,} premium customers lost", SAGE)
    with c4:
        _kpi("Highest Risk Market", top_geo,
             f"{format_percent(top_geo_v)} churn rate in this market", TEAL)

    st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)

    # Row 2 — engagement and segment detail
    e1, e2, e3 = st.columns(3)
    with e1:
        _kpi("Active Member Churn", format_percent(active_cr),
             f"{int(active['Exited'].sum()):,} of {len(active):,} active customers", AQUA)
    with e2:
        _kpi("Inactive Member Churn", format_percent(inactive_cr),
             f"{int(inactive['Exited'].sum()):,} of {len(inactive):,} inactive customers", ORANGE)
    with e3:
        gap = inactive_cr - active_cr
        _kpi("Engagement Risk Gap", f"+{format_percent(gap)}",
             "Extra churn risk from disengagement vs active peers", GOLD)
