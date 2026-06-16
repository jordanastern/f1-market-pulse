"""Client for fetching Google Trends interest-over-time data via pytrends."""

import random
import time

import pandas as pd
import requests
from pytrends.exceptions import ResponseError, TooManyRequestsError
from pytrends.request import TrendReq

RETRYABLE_EXCEPTIONS = (TooManyRequestsError, ResponseError, requests.exceptions.RequestException)


def get_interest_over_time(
    keywords: list[str],
    timeframe: str = "today 12-m",
    geo: str = "",
    max_retries: int = 4,
    backoff_base: float = 2.0,
) -> pd.DataFrame:
    last_error = None
    for attempt in range(max_retries + 1):
        try:
            pytrends = TrendReq(hl="en-US", tz=360)
            pytrends.build_payload(kw_list=keywords, timeframe=timeframe, geo=geo)
            df = pytrends.interest_over_time()
            return df.drop(columns=["isPartial"], errors="ignore")
        except RETRYABLE_EXCEPTIONS as e:
            last_error = e
            if attempt == max_retries:
                break
            sleep_seconds = backoff_base * (2**attempt) + random.uniform(0, 1)
            time.sleep(sleep_seconds)

    raise last_error
