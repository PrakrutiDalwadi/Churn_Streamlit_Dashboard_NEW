"""
Design tokens — multi-colour premium banking palette.

Six coordinated colours cover the full dashboard without clashing.
Each chart type has an assigned palette defined here so colours stay
consistent if a chart appears in multiple places.
"""

import streamlit as st

# ── Palette ──────────────────────────────────────────────────────────
TEAL        = "#0B6E6E"
TEAL_LIGHT  = "#17BEBB"
ORANGE      = "#F28C38"
GOLD        = "#F4C542"
SAGE        = "#6BA292"
AQUA        = "#8FD6D2"

BG          = "#FAFAF8"
CARD        = "#FFFFFF"
BORDER      = "#D9E2E8"
TEXT        = "#000000"
TEXT_SEC    = "#111827"

FONT_STACK  = "'Inter', 'Poppins', -apple-system, sans-serif"

# ── Chart palettes (used by charts.py) ───────────────────────────────
GEO_COLORS      = {"France": TEAL, "Germany": ORANGE, "Spain": SAGE}

AGE_COLORS      = [TEAL, AQUA, SAGE, GOLD]          # <30, 30-45, 46-60, 60+
TENURE_COLORS   = [TEAL, TEAL_LIGHT, "#0D9E9B"]     # New, Mid, Long
BALANCE_COLORS  = [GOLD, ORANGE, "#D4731C"]          # Zero, Low, High
PRODUCT_COLORS  = [TEAL, AQUA, ORANGE, GOLD]         # 1, 2, 3, 4 products
ACTIVE_COLORS   = {"Active": TEAL, "Inactive": ORANGE}
HV_COLORS       = {"Standard": SAGE, "High-Value": ORANGE}

# Risk heatmap: pale teal → orange
RISK_SCALE = [[0, "#E0F4F4"], [0.5, GOLD], [1, ORANGE]]


def inject_css():
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: {FONT_STACK};
        color: {TEXT};
        background-color: {BG};
    }}
    .main {{ background-color: {BG}; }}
    .block-container {{
        padding: 1.8rem 2.2rem 3rem 2.2rem;
        max-width: 100%;
    }}

    /* ── Sidebar ───────────────────────────────────────────────── */
    section[data-testid="stSidebar"] {{
        background: {TEAL} !important;
        border-right: none;
    }}
    section[data-testid="stSidebar"] * {{
        color: #FFFFFF !important;
    }}
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div {{
        color: #FFFFFF !important;
    }}
    section[data-testid="stSidebar"] .stMultiSelect [data-baseweb="select"] {{
        background: rgba(255,255,255,0.13) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(255,255,255,0.3) !important;
    }}
    section[data-testid="stSidebar"] hr {{
        border-color: rgba(255,255,255,0.2);
    }}
    section[data-testid="stSidebar"] .sidebar-logo {{
        font-size: 1.3rem;
        font-weight: 800;
        color: #FFFFFF !important;
        letter-spacing: -0.02em;
        margin-bottom: 0.2rem;
    }}
    section[data-testid="stSidebar"] .sidebar-sub {{
        font-size: 0.74rem;
        color: rgba(255,255,255,0.7) !important;
        margin-bottom: 1.2rem;
    }}
    section[data-testid="stSidebar"] .filter-label {{
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        color: rgba(255,255,255,0.65) !important;
        margin: 1rem 0 0.25rem 0;
    }}

    /* ── Page heading ──────────────────────────────────────────── */
    .page-header {{
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        margin-bottom: 0.3rem;
    }}
    .page-title {{
        font-size: 1.7rem;
        font-weight: 800;
        color: {TEXT};
        letter-spacing: -0.025em;
        margin: 0;
    }}
    .page-subtitle {{
        font-size: 0.85rem;
        color: {TEXT_SEC};
        margin: 0.15rem 0 0 0;
    }}
    .page-badge {{
        background: {TEAL};
        color: #FFFFFF;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 0.28rem 0.9rem;
        border-radius: 20px;
        letter-spacing: 0.04em;
    }}
    .divider {{
        border: none;
        border-top: 1px solid {BORDER};
        margin: 0.8rem 0 1.5rem 0;
    }}

    /* ── KPI cards ──────────────────────────────────────────────── */
    .kpi-wrap {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 1.4rem 1.6rem 1.3rem 1.6rem;
        position: relative;
        overflow: hidden;
    }}
    .kpi-accent {{
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        border-radius: 16px 16px 0 0;
    }}
    .kpi-label {{
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: {TEXT_SEC};
        margin-bottom: 0.5rem;
    }}
    .kpi-val {{
        font-size: 2.1rem;
        font-weight: 800;
        color: {TEXT};
        line-height: 1.05;
        letter-spacing: -0.02em;
    }}
    .kpi-sub {{
        font-size: 0.76rem;
        color: {TEXT_SEC};
        margin-top: 0.4rem;
    }}

    /* ── Chart cards ─────────────────────────────────────────────── */
    .card {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 1.4rem 1.6rem 0.6rem 1.6rem;
        margin-bottom: 1.1rem;
    }}
    .card-title {{
        font-size: 0.96rem;
        font-weight: 700;
        color: {TEXT};
        margin-bottom: 0.18rem;
    }}
    .card-sub {{
        font-size: 0.76rem;
        color: {TEXT_SEC};
        margin-bottom: 0.5rem;
    }}

    /* ── Tabs ────────────────────────────────────────────────────── */
    div.stTabs [data-baseweb="tab-list"] {{
        gap: 0.4rem;
        border-bottom: 2px solid {BORDER};
    }}
    div.stTabs [data-baseweb="tab"] {{
        font-weight: 600;
        font-size: 0.86rem;
        color: {TEXT_SEC};
        padding: 0.5rem 1.2rem;
        border-radius: 8px 8px 0 0;
        border: none;
        background: transparent;
    }}
    div.stTabs [aria-selected="true"] {{
        color: {TEAL} !important;
        background: #E5F4F4 !important;
        border-bottom: 2px solid {TEAL} !important;
    }}

    div[data-testid="stHorizontalBlock"] {{ gap: 1.1rem; }}
    .spacer {{ margin-top: 1.4rem; }}
    </style>
    """, unsafe_allow_html=True)
