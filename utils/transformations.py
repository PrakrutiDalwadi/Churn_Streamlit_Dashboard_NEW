"""
Segmentation logic.

The band cut-offs below match the definitions used in the accompanying
research paper, so the dashboard and the paper agree with each other --
worth checking both places if these ever need to change.
"""

import pandas as pd


def add_age_band(df: pd.DataFrame) -> pd.DataFrame:
    def band(age):
        if pd.isna(age):
            return "Unknown"
        if age < 30:
            return "<30"
        if age <= 45:
            return "30-45"
        if age <= 60:
            return "46-60"
        return "60+"

    df = df.copy()
    df["AgeBand"] = df["Age"].apply(band)
    return df


def add_credit_band(df: pd.DataFrame) -> pd.DataFrame:
    def band(score):
        if pd.isna(score):
            return "Unknown"
        if score < 580:
            return "Low (<580)"
        if score < 740:
            return "Medium (580-739)"
        return "High (740+)"

    df = df.copy()
    df["CreditBand"] = df["CreditScore"].apply(band)
    return df


def add_tenure_band(df: pd.DataFrame) -> pd.DataFrame:
    def band(t):
        if pd.isna(t):
            return "Unknown"
        if t <= 2:
            return "New (0-2 yrs)"
        if t <= 6:
            return "Mid-term (3-6 yrs)"
        return "Long-term (7+ yrs)"

    df = df.copy()
    df["TenureBand"] = df["Tenure"].apply(band)
    return df


def add_balance_band(df: pd.DataFrame) -> pd.DataFrame:
    def band(b):
        if pd.isna(b):
            return "Unknown"
        if b == 0:
            return "Zero-balance"
        if b < 100_000:
            return "Low-balance (<100k)"
        return "High-balance (100k+)"

    df = df.copy()
    df["BalanceBand"] = df["Balance"].apply(band)
    return df


def add_high_value_flag(df: pd.DataFrame) -> pd.DataFrame:
    """Top quartile by balance OR salary, not AND.

    A high earner who happens to keep a low balance at this particular
    bank is still a relationship worth keeping, and the reverse holds
    too -- using "and" would under-count both groups.
    """
    df = df.copy()
    if df.empty:
        df["HighValue"] = pd.Series(dtype="object")
        return df
    bal_75 = df["Balance"].quantile(0.75)
    sal_75 = df["EstimatedSalary"].quantile(0.75)
    is_hv = (df["Balance"] >= bal_75) | (df["EstimatedSalary"] >= sal_75)
    df["HighValue"] = is_hv.map({True: "High-Value", False: "Standard"})
    return df


def add_all_segments(df: pd.DataFrame) -> pd.DataFrame:
    df = add_age_band(df)
    df = add_credit_band(df)
    df = add_tenure_band(df)
    df = add_balance_band(df)
    df = add_high_value_flag(df)
    df["ChurnLabel"] = df["Exited"].map({1: "Churned", 0: "Retained"})
    return df


def safe_churn_rate(df: pd.DataFrame) -> float:
    """Plain .mean() on an empty filtered frame returns NaN rather than
    raising, which then prints "nan%" in a KPI card -- guarding here once
    is simpler than remembering to check at every call site."""
    if df is None or len(df) == 0:
        return 0.0
    return float(df["Exited"].mean())


def safe_share(numerator: float, denominator: float) -> float:
    """Guards the one division in the codebase that's actually likely to
    hit a zero denominator: balance-at-risk when a filtered selection has
    no balance at all (e.g. an all zero-balance segment)."""
    if not denominator:
        return 0.0
    return numerator / denominator
