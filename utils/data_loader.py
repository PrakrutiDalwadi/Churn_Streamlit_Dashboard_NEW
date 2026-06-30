"""
Data loading.

Written assuming the input file eventually won't look like the clean
sample we developed against -- a real export from a core banking system
shows up with stray whitespace, at least one country name spelled three
different ways, and occasionally a column missing entirely because an
upstream report changed.
"""

import os
import pandas as pd
import streamlit as st

REQUIRED_COLUMNS = [
    "CustomerId", "CreditScore", "Geography", "Gender", "Age", "Tenure",
    "Balance", "NumOfProducts", "HasCrCard", "IsActiveMember",
    "EstimatedSalary", "Exited",
]

KNOWN_GEOGRAPHIES = {"France", "Germany", "Spain"}


class DataLoadError(Exception):
    """Raised for anything that should stop the app with a plain-language
    message instead of a raw pandas traceback in front of a stakeholder."""
    pass


@st.cache_data(show_spinner=False)
def load_raw_data(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        raise DataLoadError(
            f"Couldn't find the data file at '{path}'. Check the DATA_PATH "
            "setting in your .env file, or confirm the CSV sits in the "
            "same folder as app.py."
        )

    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        raise DataLoadError("The data file exists but contains no rows.")
    except Exception as exc:  # surfacing the message to the UI deliberately
        raise DataLoadError(f"Couldn't read the data file: {exc}")

    if df.empty:
        raise DataLoadError("The data file loaded but has zero rows.")

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise DataLoadError(
            "The data file is missing expected column(s): " + ", ".join(missing)
        )

    if "Surname" in df.columns:
        df = df.drop(columns=["Surname"])

    # Trailing whitespace on Geography ("Germany ") silently breaks every
    # groupby downstream without raising anything -- worth catching here
    # rather than three chart functions away from the actual cause.
    df["Geography"] = df["Geography"].astype(str).str.strip()

    unknown_geo = set(df["Geography"].unique()) - KNOWN_GEOGRAPHIES
    if unknown_geo:
        df["Geography"] = df["Geography"].where(
            df["Geography"].isin(KNOWN_GEOGRAPHIES), other="Other"
        )

    return df
