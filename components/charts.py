"""
Chart builders — coordinated multi-colour palette.

Colour assignments are intentional and consistent:
  Geography  : France=Teal, Germany=Orange, Spain=Sage
  Age bands  : gradient Teal → Aqua → Sage → Gold (youngest → oldest)
  Tenure     : Teal shades (depth of relationship)
  Balance    : Gold → Orange → Dark-orange (rising risk)
  Products   : Teal, Aqua, Orange, Gold (1 → 4)
  Active/     Teal = healthy, Orange = at-risk
  High-value : Sage = standard, Orange = high-value (surprise risk)

Tooltips use natural-language field labels throughout.
"""

import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

from styles.theme import (
    TEAL, TEAL_LIGHT, ORANGE, GOLD, SAGE, AQUA,
    GEO_COLORS, AGE_COLORS, TENURE_COLORS, BALANCE_COLORS,
    PRODUCT_COLORS, ACTIVE_COLORS, HV_COLORS,
    CARD, BORDER, TEXT, TEXT_SEC, RISK_SCALE
)

FONT   = dict(family="Inter, Poppins, sans-serif", color=TEXT, size=13)
MARGIN = dict(l=8, r=8, t=28, b=8)


def _theme(fig, height=340):
    fig.update_layout(
        font=FONT,
        plot_bgcolor=CARD,
        paper_bgcolor=CARD,
        margin=MARGIN,
        height=height,
        legend=dict(font=dict(color=TEXT, size=12), bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(
        showgrid=False, linecolor=BORDER,
        tickfont=dict(color=TEXT), title_font=dict(color=TEXT),
    )
    fig.update_yaxes(
        showgrid=True, gridcolor="#EEF2F4", zeroline=False,
        tickfont=dict(color=TEXT), title_font=dict(color=TEXT),
    )
    return fig


def _card(title, sub=""):
    s = f'<div class="card-sub">{sub}</div>' if sub else ""
    st.markdown(
        f'<div class="card"><div class="card-title">{title}</div>{s}',
        unsafe_allow_html=True
    )

def _end(): st.markdown("</div>", unsafe_allow_html=True)
def _empty(): st.info("No data available for the current filter selection.")


# ── Tab 1 : Overall Summary ───────────────────────────────────────────

def churn_split_donut(df):
    if df.empty: return _empty()
    counts = df["ChurnLabel"].value_counts().reindex(["Retained","Churned"]).fillna(0)
    fig = go.Figure(go.Pie(
        labels=counts.index, values=counts.values, hole=0.58,
        marker=dict(colors=[TEAL_LIGHT, ORANGE]),
        textinfo="percent",
        textfont=dict(color=TEXT, size=13),
        hovertemplate="<b>%{label}</b><br>Customers: %{value:,.0f}<br>Share: %{percent}<extra></extra>",
    ))
    fig.update_layout(showlegend=True,
                      legend=dict(orientation="h", y=-0.06, font=dict(color=TEXT)))
    st.plotly_chart(_theme(fig, 320), use_container_width=True)


def churn_by_products(df):
    if df.empty: return _empty()
    g = df.groupby("NumOfProducts").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count")
    ).reset_index()
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = [PRODUCT_COLORS[min(i, len(PRODUCT_COLORS)-1)]
              for i in range(len(g))]
    fig = go.Figure(go.Bar(
        x=g["NumOfProducts"].astype(str), y=g["ChurnPct"],
        marker_color=colors,
        customdata=g[["Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>%{x} product(s) held</b><br>"
            "Churn rate: %{customdata[1]:.1f}%<br>"
            "Customers in segment: %{customdata[0]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_xaxes(title="Number of products held")
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig), use_container_width=True)


def churn_by_activity(df):
    if df.empty: return _empty()
    g = df.groupby("IsActiveMember").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count")
    ).reset_index()
    g["Label"] = g["IsActiveMember"].map({1:"Active",0:"Inactive"})
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = [ACTIVE_COLORS.get(lbl, TEAL) for lbl in g["Label"]]
    fig = go.Figure(go.Bar(
        x=g["Label"], y=g["ChurnPct"], marker_color=colors,
        customdata=g[["Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>%{x} members</b><br>"
            "Churn rate: %{customdata[1]:.1f}%<br>"
            "Customers: %{customdata[0]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig, 300), use_container_width=True)


def churn_by_credit_band(df):
    if df.empty: return _empty()
    order = ["Low (<580)","Medium (580-739)","High (740+)"]
    g = df.groupby("CreditBand").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count")
    ).reindex(order).dropna().reset_index()
    g["ChurnPct"] = g["ChurnRate"] * 100
    palette = [ORANGE, GOLD, SAGE]
    fig = go.Figure(go.Bar(
        x=g["CreditBand"], y=g["ChurnPct"],
        marker_color=palette[:len(g)],
        customdata=g[["Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Churn rate: %{customdata[1]:.1f}%<br>"
            "Customers: %{customdata[0]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig, 300), use_container_width=True)


# ── Tab 2 : Geography ─────────────────────────────────────────────────

def churn_by_geography(df):
    if df.empty: return _empty()
    g = df.groupby("Geography").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count"), Churned=("Exited","sum")
    ).reset_index().sort_values("ChurnRate", ascending=False)
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = [GEO_COLORS.get(geo, TEAL) for geo in g["Geography"]]
    fig = go.Figure(go.Bar(
        x=g["Geography"], y=g["ChurnPct"], marker_color=colors,
        customdata=g[["Churned","Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>Country: %{x}</b><br>"
            "Churn rate: %{customdata[2]:.1f}%<br>"
            "Customers lost: %{customdata[0]:,.0f}<br>"
            "Total customers: %{customdata[1]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig), use_container_width=True)


def geography_volume(df):
    if df.empty: return _empty()
    counts = df["Geography"].value_counts()
    colors = [GEO_COLORS.get(g, TEAL) for g in counts.index]
    fig = go.Figure(go.Pie(
        labels=counts.index, values=counts.values, hole=0.52,
        marker=dict(colors=colors),
        textinfo="percent+label",
        textfont=dict(color=TEXT, size=12),
        hovertemplate="<b>%{label}</b><br>%{value:,.0f} customers (%{percent})<extra></extra>",
    ))
    fig.update_layout(showlegend=False)
    st.plotly_chart(_theme(fig, 300), use_container_width=True)


def geo_gender_heatmap(df):
    if df.empty: return _empty()
    pivot = df.pivot_table(index="Geography", columns="Gender",
                           values="Exited", aggfunc="mean") * 100
    fig = go.Figure(go.Heatmap(
        z=pivot.values, x=list(pivot.columns), y=list(pivot.index),
        colorscale=RISK_SCALE,
        text=[[f"{v:.1f}%" for v in row] for row in pivot.values],
        texttemplate="%{text}", textfont=dict(color=TEXT, size=13),
        hovertemplate="<b>%{y} — %{x}</b><br>Churn rate: %{z:.1f}%<extra></extra>",
        colorbar=dict(title="Churn %", tickfont=dict(color=TEXT)),
    ))
    st.plotly_chart(_theme(fig, 280), use_container_width=True)


def geo_age_heatmap(df):
    if df.empty: return _empty()
    order = ["<30","30-45","46-60","60+"]
    pivot = df.pivot_table(index="Geography", columns="AgeBand",
                           values="Exited", aggfunc="mean").reindex(columns=order) * 100
    fig = go.Figure(go.Heatmap(
        z=pivot.values, x=list(pivot.columns), y=list(pivot.index),
        colorscale=RISK_SCALE,
        text=[[f"{v:.1f}%" if v==v else "" for v in row] for row in pivot.values],
        texttemplate="%{text}", textfont=dict(color=TEXT, size=13),
        hovertemplate="<b>%{y} — age band %{x}</b><br>Churn rate: %{z:.1f}%<extra></extra>",
        colorbar=dict(title="Churn %", tickfont=dict(color=TEXT)),
    ))
    st.plotly_chart(_theme(fig, 280), use_container_width=True)


# ── Tab 3 : Age & Tenure ──────────────────────────────────────────────

def churn_by_age_band(df):
    if df.empty: return _empty()
    order = ["<30","30-45","46-60","60+"]
    g = df.groupby("AgeBand").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count"), Churned=("Exited","sum")
    ).reindex(order).dropna().reset_index()
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = AGE_COLORS[:len(g)]
    fig = go.Figure(go.Bar(
        x=g["AgeBand"], y=g["ChurnPct"], marker_color=colors,
        customdata=g[["Churned","Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>Age band: %{x}</b><br>"
            "Churn rate: %{customdata[2]:.1f}%<br>"
            "Customers lost: %{customdata[0]:,.0f}<br>"
            "Segment size: %{customdata[1]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig), use_container_width=True)


def churn_by_tenure_band(df):
    if df.empty: return _empty()
    order = ["New (0-2 yrs)","Mid-term (3-6 yrs)","Long-term (7+ yrs)"]
    g = df.groupby("TenureBand").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count")
    ).reindex(order).dropna().reset_index()
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = TENURE_COLORS[:len(g)]
    fig = go.Figure(go.Bar(
        x=g["TenureBand"], y=g["ChurnPct"], marker_color=colors,
        customdata=g[["Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Churn rate: %{customdata[1]:.1f}%<br>"
            "Customers: %{customdata[0]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig), use_container_width=True)


def age_distribution(df):
    if df.empty: return _empty()
    fig = go.Figure()
    for label, color in [("Retained", TEAL_LIGHT), ("Churned", ORANGE)]:
        sub = df[df["ChurnLabel"] == label]
        fig.add_trace(go.Histogram(
            x=sub["Age"], name=label, marker_color=color,
            opacity=0.78, nbinsx=38,
            hovertemplate=f"<b>{label}</b><br>Age: %{{x}}<br>Customers: %{{y}}<extra></extra>",
        ))
    fig.update_layout(barmode="overlay", showlegend=True)
    fig.update_xaxes(title="Age")
    fig.update_yaxes(title="Customers")
    st.plotly_chart(_theme(fig), use_container_width=True)


def tenure_age_bubble(df):
    if df.empty: return _empty()
    bubble = (
        df.groupby(["TenureBand","AgeBand"])
        .agg(ChurnRate=("Exited","mean"), Count=("Exited","count"))
        .reset_index()
    )
    bubble["ChurnRatePct"] = bubble["ChurnRate"] * 100
    fig = px.scatter(
        bubble, x="TenureBand", y="AgeBand",
        size="Count", color="ChurnRatePct",
        color_continuous_scale=RISK_SCALE, size_max=55,
    )
    fig.update_traces(
        hovertemplate=(
            "<b>%{y} / %{x}</b><br>"
            "Churn rate: %{marker.color:.1f}%<br>"
            "Customers: %{marker.size}<extra></extra>"
        )
    )
    fig.update_coloraxes(colorbar_title="Churn %",
                         colorbar_tickfont=dict(color=TEXT))
    st.plotly_chart(_theme(fig, 360), use_container_width=True)


# ── Tab 4 : High-Value ────────────────────────────────────────────────

def churn_by_balance_band(df):
    if df.empty: return _empty()
    order = ["Zero-balance","Low-balance (<100k)","High-balance (100k+)"]
    g = df.groupby("BalanceBand").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count")
    ).reindex(order).dropna().reset_index()
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = BALANCE_COLORS[:len(g)]
    fig = go.Figure(go.Bar(
        x=g["BalanceBand"], y=g["ChurnPct"], marker_color=colors,
        customdata=g[["Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Churn rate: %{customdata[1]:.1f}%<br>"
            "Customers: %{customdata[0]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig), use_container_width=True)


def high_value_comparison(df):
    if df.empty: return _empty()
    g = df.groupby("HighValue").agg(
        ChurnRate=("Exited","mean"), Count=("Exited","count"), Churned=("Exited","sum")
    ).reset_index()
    g["ChurnPct"] = g["ChurnRate"] * 100
    colors = [HV_COLORS.get(lbl, TEAL) for lbl in g["HighValue"]]
    fig = go.Figure(go.Bar(
        x=g["HighValue"], y=g["ChurnPct"], marker_color=colors,
        customdata=g[["Churned","Count","ChurnPct"]].values,
        text=[f"{v:.1f}%" for v in g["ChurnPct"]],
        textposition="outside", textfont=dict(color=TEXT, size=12),
        hovertemplate=(
            "<b>%{x} customers</b><br>"
            "Churn rate: %{customdata[2]:.1f}%<br>"
            "Customers lost: %{customdata[0]:,.0f}<br>"
            "Segment size: %{customdata[1]:,.0f}<extra></extra>"
        ),
    ))
    fig.update_yaxes(title="Churn rate (%)")
    st.plotly_chart(_theme(fig, 300), use_container_width=True)


def balance_salary_scatter(df):
    if df.empty: return _empty()
    sample = df.sample(min(3000, len(df)), random_state=42)
    fig = go.Figure()
    for label, color in [("Retained", AQUA), ("Churned", ORANGE)]:
        sub = sample[sample["ChurnLabel"] == label]
        fig.add_trace(go.Scattergl(
            x=sub["EstimatedSalary"], y=sub["Balance"],
            mode="markers", name=label,
            marker=dict(color=color, size=6, opacity=0.55),
            hovertemplate=(
                f"<b>{label}</b><br>"
                "Salary: \u20ac%{x:,.0f}<br>"
                "Balance: \u20ac%{y:,.0f}<extra></extra>"
            ),
        ))
    fig.update_xaxes(title="Estimated annual salary (\u20ac)")
    fig.update_yaxes(title="Account balance (\u20ac)")
    fig.update_layout(showlegend=True)
    st.plotly_chart(_theme(fig, 400), use_container_width=True)
