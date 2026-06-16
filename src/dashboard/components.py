"""Reusable Streamlit UI components for the F1 Market Pulse dashboard."""

import streamlit as st
import pandas as pd


def render_trend_chart(df: pd.DataFrame, title: str = "Search interest over time") -> None:
    st.subheader(title)
    st.line_chart(df)
