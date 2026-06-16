import streamlit as st

from src.ingest import ergast, trends
from src.dashboard import components

st.set_page_config(page_title="F1 Market Pulse", layout="wide")

st.title("F1 Market Pulse")
st.caption("Sponsor exposure value, powered by Ergast race data + Google Trends interest.")


@st.cache_data(ttl=3600)
def load_constructor_standings(season: int):
    return ergast.get_constructor_standings_df(season)


@st.cache_data(ttl=3600)
def load_trends(keywords: list[str], timeframe: str):
    return trends.get_interest_over_time(keywords, timeframe=timeframe)


with st.sidebar:
    st.header("Filters")
    season = st.number_input("Season", min_value=1950, max_value=2025, value=2025, step=1)
    top_n = st.slider("Constructors to compare", min_value=2, max_value=5, value=5)
    timeframe = st.selectbox(
        "Trends timeframe",
        options=["today 3-m", "today 12-m", "today 5-y"],
        index=1,
    )

standings_df = load_constructor_standings(season)

if standings_df.empty:
    st.warning(f"No constructor standings found for {season}.")
    st.stop()

st.subheader(f"{season} Constructor Standings")
col1, col2 = st.columns([2, 3])

with col1:
    st.dataframe(standings_df, hide_index=True, use_container_width=True)

with col2:
    st.bar_chart(standings_df.set_index("constructor")["points"])

top_constructors = standings_df.head(top_n)["constructor"].tolist()
keywords = [f"{name} F1" for name in top_constructors]

st.divider()
st.subheader("Google search interest")
st.caption(f"Keywords: {', '.join(keywords)}")

try:
    trends_df = load_trends(keywords, timeframe)
    trends_df.columns = top_constructors
    components.render_trend_chart(trends_df, title=f"Search interest — {timeframe}")
except Exception as e:
    st.error(f"Could not load Google Trends data: {e}")
