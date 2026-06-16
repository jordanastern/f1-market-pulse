# F1 Market Pulse

A Streamlit dashboard that estimates F1 sponsor exposure value by combining
race/team/driver data from the Ergast API with public interest signals from
Google Trends.

## Project layout

```
f1-market-pulse/
├── app.py                  # Streamlit entrypoint
├── requirements.txt
├── .streamlit/
│   └── config.toml         # Streamlit theme/server config
├── data/
│   ├── raw/                # Untouched API responses (json/csv)
│   └── processed/          # Cleaned/merged datasets used by the dashboard
├── src/
│   ├── ingest/              # Pulls data from external sources
│   │   ├── ergast.py        # Ergast F1 API client
│   │   └── trends.py        # Google Trends (pytrends) client
│   ├── transform/           # Cleans & joins raw data into analysis-ready tables
│   │   └── build_dataset.py
│   └── dashboard/           # Streamlit UI components/pages
│       └── components.py
├── notebooks/               # Scratch analysis / exploration
└── tests/                   # Unit tests for ingest & transform logic
```

## Data sources

- **Ergast F1 API** — historical race results, constructors, drivers, standings.
  Note: the original `ergast.com` API stopped serving live data after the 2024
  season; this project should point at the community-maintained mirror
  (`https://api.jolpi.ca/ergast/`) or a local archive if you need 2025+ data.
- **Google Trends** (via `pytrends`) — search interest over time for teams,
  drivers, and sponsors, used as a proxy for brand exposure/value.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the dashboard

```bash
streamlit run app.py
```

## Roadmap

- [ ] Ergast ingest client + local caching
- [ ] Google Trends ingest client + rate-limit handling
- [ ] Merge race calendar with trends data by date/team/driver
- [ ] Sponsor exposure scoring model
- [ ] Streamlit pages: overview, team drill-down, sponsor comparison
