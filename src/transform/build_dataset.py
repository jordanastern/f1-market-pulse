"""Merges Ergast results/standings with Google Trends interest data into an
analysis-ready dataset for the dashboard."""

import pandas as pd


def merge_results_with_trends(results_df: pd.DataFrame, trends_df: pd.DataFrame, on: str = "date") -> pd.DataFrame:
    return results_df.merge(trends_df, on=on, how="left")
