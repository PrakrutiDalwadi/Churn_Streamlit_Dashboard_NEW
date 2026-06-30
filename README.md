# Customer Segmentation & Churn Pattern Analytics

A Streamlit dashboard for exploring customer churn across a 10,000-record
European retail banking dataset (France, Germany, Spain), built as part of
a Unified Mentor capstone project.

## Why this exists

An aggregate churn rate ("20% of customers left") doesn't tell a retention
team anything they can act on. This dashboard exists to answer the
follow-up questions instead: which segments are actually driving that 20%,
how does it differ by country, and is the bank losing its most valuable
relationships or its least valuable ones. Everything here is built around
filtering down to a segment and reading the churn rate, the balance at
risk, and the volume in one place, rather than re-running a notebook every
time someone in a meeting asks "what about just Germany?"

## Key findings (at default filters)

- Overall churn rate: 20.4% (2,037 of 10,000 customers)
- Germany churns at roughly double the rate of France and Spain (32.4% vs. ~16%)
- Customers aged 46-60 in Germany churn at 67.3% -- the highest-risk segment in the dataset
- Customers with 3+ products churn far more than those with 1-2, the opposite of the usual cross-sell assumption
- Churned customers hold 14.8% of total balance despite being ~20% of accounts

## Folder structure

```
streamlit_app/
├── app.py                  # page layout and wiring only
├── European_Bank.csv       # source data
├── requirements.txt
├── .env.example
├── components/
│   ├── filters.py           # sidebar filter controls
│   ├── kpi_cards.py          # headline + supporting KPI cards
│   └── charts.py             # all Plotly figure builders
├── utils/
│   ├── data_loader.py        # CSV loading + validation
│   ├── transformations.py    # segmentation logic (age/credit/tenure/balance bands)
│   └── formatters.py         # currency / percent / count formatting
└── styles/
    └── theme.py               # colour tokens + injected CSS
```

`app.py` only orchestrates: load data, render filters, render KPIs, render
tabs. Anything more specific than that lives in one of the three
sub-packages, so a change to (say) the colour palette touches one file
instead of nine.

## Architecture notes

**Why Streamlit, not Power BI or Dash.** Power BI is the natural choice if
this were going straight to a business stakeholder with no code involved,
but it doesn't fit a capstone project meant to demonstrate the analysis
itself. Dash gives more layout control than Streamlit but at a real cost
in boilerplate for something this size. Streamlit was the right trade-off
for a project that needs to be readable, deployable for free, and built by
one person in a reasonable timeframe -- the layout limitations were worked
around with custom CSS rather than switching frameworks.

**Why the KPI cards are custom HTML instead of `st.metric`.** `st.metric`
is fine for a single number but doesn't support the kind of size hierarchy
this dashboard needed (one hero metric, several quieter ones). A small
`.kpi-card` / `.kpi-card-hero` CSS pair solved that without pulling in a
component library for two div styles.

**Why segmentation logic lives in `utils/transformations.py` and not
inline in `app.py`.** The same band definitions (age bands, credit bands,
etc.) are also used in the research paper for this project. Keeping them
in one importable module is the only way to guarantee the dashboard and
the paper don't quietly drift apart if a cutoff changes.

## Local setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) copy the example env file if you want to override the data path
cp .env.example .env

# 4. Run it
streamlit run app.py
```

The app opens at `http://localhost:8501`. The CSV must sit in the same
folder as `app.py` unless `DATA_PATH` is set otherwise (see `.env.example`).

### Using Poetry instead of venv (optional)

```bash
poetry init --no-interaction
poetry add streamlit pandas plotly python-dotenv
poetry run streamlit run app.py
```

## Deploying for a live link

1. Push this folder to a public GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Point it at `app.py` in the repo. Streamlit Cloud installs
   `requirements.txt` automatically and gives back a public URL.

No secrets or API keys are required for this project, so there's nothing
to configure in Streamlit Cloud's secrets manager beyond the default.

## Known limitations

- The dataset is a single snapshot (one `Year` value), so there's no
  trend-over-time view -- every chart is a point-in-time segmentation cut.
- "High-value" is a quartile-based heuristic (top 25% by balance or
  salary), not a bank-defined tier -- it's a reasonable proxy for this
  analysis, not a regulatory or product classification.
