"""
Sidebar filters — teal background, white text, clean groupings.
Section labels are small-caps style headings rather than markdown H3
so they don't compete visually with the page title.
"""

import streamlit as st


def render_sidebar_filters(df):
    st.sidebar.markdown(
        '<div class="sidebar-logo">Churn Analytics</div>'
        '<div class="sidebar-sub">European Retail Banking</div>',
        unsafe_allow_html=True,
    )
    st.sidebar.divider()

    if df.empty:
        st.sidebar.warning("No records loaded.")
        return df

    st.sidebar.markdown('<div class="filter-label">Geography</div>', unsafe_allow_html=True)
    geo = st.sidebar.multiselect(
        "", sorted(df["Geography"].dropna().unique()),
        default=sorted(df["Geography"].dropna().unique()), key="geo",
        label_visibility="collapsed",
    )

    st.sidebar.markdown('<div class="filter-label">Gender</div>', unsafe_allow_html=True)
    gender = st.sidebar.multiselect(
        "", sorted(df["Gender"].dropna().unique()),
        default=sorted(df["Gender"].dropna().unique()), key="gender",
        label_visibility="collapsed",
    )

    st.sidebar.markdown('<div class="filter-label">Age Band</div>', unsafe_allow_html=True)
    age_opts = ["<30","30-45","46-60","60+"]
    age = st.sidebar.multiselect("", age_opts, default=age_opts, key="age",
                                  label_visibility="collapsed")

    st.sidebar.markdown('<div class="filter-label">Tenure</div>', unsafe_allow_html=True)
    ten_opts = ["New (0-2 yrs)","Mid-term (3-6 yrs)","Long-term (7+ yrs)"]
    tenure = st.sidebar.multiselect("", ten_opts, default=ten_opts, key="tenure",
                                     label_visibility="collapsed")

    st.sidebar.markdown('<div class="filter-label">Balance Segment</div>', unsafe_allow_html=True)
    bal_opts = ["Zero-balance","Low-balance (<100k)","High-balance (100k+)"]
    balance = st.sidebar.multiselect("", bal_opts, default=bal_opts, key="balance",
                                      label_visibility="collapsed")

    st.sidebar.markdown('<div class="filter-label">Activity Status</div>', unsafe_allow_html=True)
    activity = st.sidebar.radio("", ["All","Active only","Inactive only"],
                                 index=0, key="activity", label_visibility="collapsed")

    filtered = df[
        df["Geography"].isin(geo) &
        df["Gender"].isin(gender) &
        df["AgeBand"].isin(age) &
        df["TenureBand"].isin(tenure) &
        df["BalanceBand"].isin(balance)
    ]
    if activity == "Active only":
        filtered = filtered[filtered["IsActiveMember"] == 1]
    elif activity == "Inactive only":
        filtered = filtered[filtered["IsActiveMember"] == 0]

    st.sidebar.divider()
    st.sidebar.markdown(
        f'<div style="font-size:0.78rem;color:rgba(255,255,255,0.7);">'
        f'<b style="color:#FFFFFF;">{len(filtered):,}</b> customers in selection</div>',
        unsafe_allow_html=True,
    )
    return filtered
