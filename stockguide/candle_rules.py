"""Two candle rules found in the PSE's own history (trained to 2022, tested 2023 on).

Rule 1, "strong close, then a fall": the stock closes at the day's high with
no upper shadow (close location 0.867+ of the range) on a range at least
1.37 times its 14-day average. Within 10 trading days it fell 58-62% of the
time from 2023 on, against 48-54% for all liquid stocks.

Rule 2, "washed-out close, then a bounce": the close sits in the bottom
11% of a wide range (1.37x average or more) after a 3-day drop of 2.6% or
more, while the PSEi is not in an uptrend. It rose within 10 days 59-61% of
the time from 2023 on, against about 49% normally.

Both apply only to liquid stocks (20-day traded value P5M+, price P1+).
"""
import numpy as np
import pandas as pd

from . import storage

CLV_HIGH, CLV_LOW = 0.867, 0.111
MIN_SIZE = 1.3725           # day's range / 14-day average range
DROP3 = -0.0256             # 3-day return for Rule 2
MIN_VALUE, MIN_PRICE = 5_000_000, 1.0


def index_trend(index: pd.DataFrame) -> pd.Series:
    """+1 uptrend, -1 downtrend, 0 mixed (close and 50-day vs 200-day average)."""
    c = index["close"]
    s50, s200 = c.rolling(50).mean(), c.rolling(200).mean()
    t = pd.Series(0, index=c.index)
    t[(c > s200) & (s50 > s200)] = 1
    t[(c < s200) & (s50 < s200)] = -1
    return t


def flags(df: pd.DataFrame, trend: pd.Series) -> pd.DataFrame:
    """Rule 1 and Rule 2 for one stock's candles, plus the range size used to rank."""
    o, h, l, c, v = df["open"], df["high"], df["low"], df["close"], df["volume"]
    rng = (h - l).replace(0, np.nan)
    size = (h - l) / (h - l).rolling(14).mean()
    clv = (c - l) / rng
    upper = (h - np.maximum(o, c)) / rng
    liquid = ((c * v).rolling(20).mean() >= MIN_VALUE) & (c >= MIN_PRICE) & (v > 0)
    tr = trend.reindex(df.index).ffill()
    r1 = liquid & (clv >= CLV_HIGH) & (upper <= 0) & (size >= MIN_SIZE)
    r2 = liquid & (clv <= CLV_LOW) & (c / c.shift(3) - 1 <= DROP3) & (size >= MIN_SIZE) & (tr <= 0)
    return pd.DataFrame({"r1": r1.fillna(False), "r2": r2.fillna(False), "size": size})


def panels(market: str, symbols, index: pd.DataFrame) -> dict:
    """Wide (date x symbol) frames of Rule 1, Rule 2 and range size."""
    trend = index_trend(index)
    r1, r2, size = {}, {}, {}
    for sym in symbols:
        f = flags(storage.load(market, sym), trend)
        r1[sym], r2[sym], size[sym] = f["r1"], f["r2"], f["size"]
    return {"r1": pd.DataFrame(r1).fillna(False).astype(bool),
            "r2": pd.DataFrame(r2).fillna(False).astype(bool),
            "size": pd.DataFrame(size)}
