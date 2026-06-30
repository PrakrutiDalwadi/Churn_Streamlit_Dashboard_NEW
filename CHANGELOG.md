# Changelog

This tracks the actual stages this project went through, not a simulated
commit history -- there are two real revisions so far.

## v1.0.0 -- Initial dashboard

- First working version: sidebar filters, KPI row, four analysis tabs
  (Overall Summary, Geography, Age & Tenure, High-Value Explorer)
- Segmentation logic for age, credit score, tenure, and balance bands
- Single-file `app.py`, default Streamlit styling

## v2.0.0 -- Design system and modular rewrite

- Restructured into `components/`, `utils/`, and `styles/` packages;
  `app.py` reduced to page wiring only
- Replaced default theme with a restrained slate-blue / crimson palette
  (crimson reserved for churn and high-risk callouts only)
- Switched typography to Inter, removed decorative icons from headers
- Rebuilt the KPI row as an asymmetric layout (one hero metric, three
  quieter supporting metrics) instead of five equal-width boxes
- Added natural-language chart tooltips and consistent currency/percent
  formatting (`€4.21M`, `24.8%`) in place of raw values
- Added defensive handling for missing files, missing columns, empty
  filtered selections, unrecognised geography values, and zero-denominator
  calculations, with user-facing messages instead of stack traces
- Added empty-state messaging ("No data found for the selected filters.")
  across every chart and the KPI section
- Added `.env.example` and a `DATA_PATH` override for the data file location

## v2.1.0 -- Visual redesign to teal/orange SaaS-style UI

- Replaced slate-blue palette with teal (#0B6E6E / #17BEBB) and orange
  (#F28C38) accent, matching a modern analytics dashboard reference
- KPI row redesigned: hero churn rate card in solid teal, balance-at-risk
  in orange, three supporting white cards in a second row with engagement gap
- Sidebar switched to teal background with white text and rounded filter
  controls; empty labels removed so section headings drive the grouping
- All charts wrapped in white rounded-corner card containers with title
  and subtitle above each figure for context at a glance
- Typography switched to Inter (Google Fonts); all text labels and
  chart tick fonts forced to near-black to meet the black-text requirement
- Heatmap colour scale updated to pale teal → orange (risk direction reads
  visually without needing a legend explanation)
- Chart layout made asymmetric in several tabs (e.g. donut at 1:1.3 ratio
  with product-count bar) rather than always equal-width columns
- Removed all emoji from headers and section labels
- Page background set to #FAFAF8; card backgrounds #FFFFFF with
  1px #D9E2E8 border and 14px border-radius throughout

## v2.2.0 -- Multi-colour coordinated palette

- Expanded from two colours to six: Teal, Light Teal, Orange, Gold,
  Sage, Aqua — each assigned to a specific semantic role
- Geography bars: France=Teal, Germany=Orange, Spain=Sage (consistent
  across bar chart and volume donut)
- Age band bars: gradient Teal → Aqua → Sage → Gold (youngest → oldest)
- Tenure bars: Teal shades (depth of relationship metaphor)
- Balance bars: Gold → Orange → Dark-Orange (rising asset risk)
- Product bars: Teal, Aqua, Orange, Gold (1→4 products)
- Active/Inactive: Teal = healthy, Orange = at-risk
- KPI cards now use per-metric top-border accent strips:
  Churn Rate=Gold, Balance at Risk=Orange, High-Value=Sage,
  Market Risk=Teal, Active=Aqua, Inactive=Orange, Gap=Gold
- Heatmap scale updated to pale-teal → gold → orange for three-point
  gradient that reads directionally without needing a legend
- Natural-language tooltips on every chart including segment size counts
- All chart textfont and axis tickfont forced to #000000 throughout
