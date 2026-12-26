import json

import pandas as pd
import pytest

from stockguide import macro, storage, track


def frame(scores: dict) -> pd.DataFrame:
    rows = [dict(symbol=s, score=v, close=10.0, liquid=True, sma200=9.0, sma50=9.5, hi52=10.5, rsi14=60,
                 value20=1e8, atr14=0.2) for s, v in scores.items()]
    return pd.DataFrame(rows)


@pytest.fixture
def market(tmp_path, monkeypatch):
    """Candles for A and B: open 10 then 12, close 11 then 13, on weekdays from 30 Nov 2026."""
    days = pd.bdate_range("2026-11-30", "2027-01-08")
    candles = {s: pd.DataFrame({"open": [10.0 + 2 * (i > 0) for i in range(len(days))],
                                "close": [11.0 + 2 * (i > 0) for i in range(len(days))]}, index=days)
               for s in ("A", "B")}
    monkeypatch.setattr(storage, "load", lambda m, s, kind="stocks": candles.get(s, pd.DataFrame(columns=["open", "close"])))
    monkeypatch.setattr(track, "REPORTS_DIR", tmp_path)
    monkeypatch.setattr(macro, "adjust_buys", lambda m, cand: cand)   # tested in test_macro
    return tmp_path


def test_starts_invested_fills_next_open_and_sells_at_month_end(market):
    d0, d1 = pd.Timestamp("2026-11-30"), pd.Timestamp("2026-12-01")
    lines = track.run("us", d0, frame({"A": 90, "B": 80}), 100.0)
    assert "buying A, B at the next open" in lines[0]
    acct = track.load("us")
    assert acct["pos"] == {} and acct["orders"]["buy"] == ["A", "B"]
    # Next day: bought at that day's open (12), equal amounts of $20,000 / 40 slots.
    lines = track.run("us", d1, frame({"A": 90, "B": 80}), 101.0)
    acct = track.load("us")
    assert set(acct["pos"]) == {"A", "B"} and acct["pos"]["A"]["entry"] == 12.0
    assert acct["pos"]["A"]["shares"] == 41   # 500 / (12 * 1.00053)
    assert acct["orders"] is None and any("bought 41 A" in x for x in lines)
    # Same data again: nothing changes.
    assert track.run("us", d1, frame({"A": 90, "B": 80}), 101.0) == []
    # Mid-month a low score does nothing; at the month-end it places a sell.
    assert track.run("us", pd.Timestamp("2026-12-15"), frame({"A": 50, "B": 80}), 102.0) == []
    lines = track.run("us", pd.Timestamp("2026-12-31"), frame({"A": 50, "B": 80}), 103.0)
    assert lines == ["Paper account sells A at the next open (score below 60)."]
    lines = track.run("us", pd.Timestamp("2027-01-04"), frame({"A": 50, "B": 80}), 104.0)
    acct = track.load("us")
    assert "A" not in acct["pos"] and acct["trades"][0]["symbol"] == "A"
    s = track.summary("us")
    assert s["closed"] == 1 and s["index_ret"] == pytest.approx(0.04)
    assert json.loads((market / "track_us.json").read_text())["start"] == "2026-11-30"


def test_board_lots_on_the_pse(market):
    track.run("ph", pd.Timestamp("2026-11-30"), frame({"A": 90}), 100.0)
    track.run("ph", pd.Timestamp("2026-12-01"), frame({"A": 90}), 100.0)
    shares = track.load("ph")["pos"]["A"]["shares"]
    assert shares % 100 == 0 and shares * 12 <= 100_000   # ₱1,000,000 / 10 slots, lots of 100
