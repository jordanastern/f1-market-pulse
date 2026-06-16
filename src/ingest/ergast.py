"""Client for fetching F1 race/team/driver data from the Ergast-compatible API."""

import requests

BASE_URL = "https://api.jolpi.ca/ergast/f1"


def get_season_results(season: int) -> dict:
    response = requests.get(f"{BASE_URL}/{season}/results.json", params={"limit": 1000})
    response.raise_for_status()
    return response.json()


def get_constructor_standings(season: int) -> dict:
    response = requests.get(f"{BASE_URL}/{season}/constructorStandings.json")
    response.raise_for_status()
    return response.json()


def get_constructor_standings_df(season: int):
    import pandas as pd

    data = get_constructor_standings(season)
    standings_lists = data["MRData"]["StandingsTable"]["StandingsLists"]
    if not standings_lists:
        return pd.DataFrame(columns=["position", "constructor", "nationality", "points", "wins"])

    rows = [
        {
            "position": int(s["position"]),
            "constructor": s["Constructor"]["name"],
            "nationality": s["Constructor"]["nationality"],
            "points": float(s["points"]),
            "wins": int(s["wins"]),
        }
        for s in standings_lists[0]["ConstructorStandings"]
    ]
    return pd.DataFrame(rows).sort_values("position").reset_index(drop=True)


def get_driver_standings(season: int) -> dict:
    response = requests.get(f"{BASE_URL}/{season}/driverStandings.json")
    response.raise_for_status()
    return response.json()
