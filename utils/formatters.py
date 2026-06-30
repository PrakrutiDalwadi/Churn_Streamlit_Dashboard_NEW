"""
Human-readable number formatting.

Pandas/Plotly will happily render 4210500.52 or 0.24814825 -- technically
correct, not something to put in front of a relationship manager or a
regulator. Centralising it here also means if this dashboard ever feeds
the research paper or a slide export, the numbers are formatted the
same way everywhere instead of drifting apart over time.
"""


def format_currency(value, currency="\u20ac"):
    """4210500.52 -> '\u20ac4.21M', 248100 -> '\u20ac248.1K', 820 -> '\u20ac820'"""
    try:
        value = float(value)
    except (TypeError, ValueError):
        return "\u2014"

    sign = "-" if value < 0 else ""
    value = abs(value)

    if value >= 1_000_000:
        return f"{sign}{currency}{value / 1_000_000:.2f}M"
    if value >= 1_000:
        return f"{sign}{currency}{value / 1_000:.1f}K"
    return f"{sign}{currency}{value:,.0f}"


def format_count(value):
    """4210 -> '4,210'. Kept separate from currency so a raw customer
    count never accidentally picks up a currency symbol from a shared
    helper."""
    try:
        return f"{int(value):,}"
    except (TypeError, ValueError):
        return "\u2014"


def format_percent(value, decimals=1, already_percent=False):
    """0.2481 -> '24.8%'.

    already_percent exists because groupby().mean() on a 0/1 churn flag
    returns a 0-1 fraction, but some intermediate calculations end up on
    a 0-100 scale -- easy to mix up, so the function asks explicitly
    rather than guessing from magnitude.
    """
    try:
        value = float(value)
    except (TypeError, ValueError):
        return "\u2014"
    pct = value if already_percent else value * 100
    return f"{pct:.{decimals}f}%"
