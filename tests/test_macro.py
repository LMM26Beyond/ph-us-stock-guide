import numpy as np
import pandas as pd

from stockguide import candle_rules, macro


def _index(closes):
    d = pd.bdate_range("2024-01-01", periods=len(closes))
    return pd.DataFrame({"close": closes}, index=d)


def test_shock_needs_a_cause_and_a_weak_index_then_clears():
    up = list(np.linspace(100, 120, 80))
    down = list(np.linspace(120, 100, 30))
    back = list(np.linspace(100, 130, 60))
    idx = _index(up + down + back)
    g = pd.DataFrame({"fear": False}, index=idx.index)
    g.iloc[60:65] = True        # gauge fires while the index is still above its average
    g.iloc[100:105] = True      # fires again once the index has dropped below it
    st = macro.shock_state(idx, g, clear_days=10)
    assert not st["shock"].iloc[:100].any()
    assert st["event"].iloc[100] == "sell"
    buy = st.index[st["event"] == "buy"]
    assert len(buy) == 1 and buy[0] >= idx.index[105 + 10 - 1]
    assert not st["shock"].iloc[-1]


def test_classify_headlines():
    assert macro.classify("Peso slumps to record low vs dollar") == "peso"
    assert macro.classify("Russia launches invasion of neighbour") == "war"
    assert macro.classify("Jollibee opens 100th store") is None


def test_candle_rules():
    d = pd.bdate_range("2024-01-01", periods=40)
    c = np.full(40, 10.0)
    df = pd.DataFrame({"open": c - 0.05, "high": c + 0.05, "low": c - 0.05, "close": c,
                       "volume": 1_000_000.0}, index=d)
    # Day 30: wide range, close at the high -> Rule 1.
    df.iloc[30] = [9.6, 10.4, 9.5, 10.4, 1_000_000]
    # Days 33-35: falling, day 35 wide range closing at the low in a non-uptrend -> Rule 2.
    df.iloc[33] = [10.3, 10.35, 10.0, 10.05, 1_000_000]
    df.iloc[34] = [10.0, 10.05, 9.8, 9.85, 1_000_000]
    df.iloc[35] = [9.9, 10.0, 9.2, 9.21, 1_000_000]
    f = candle_rules.flags(df, pd.Series(0, index=d))
    assert f["r1"].iloc[30] and f["r1"].sum() == 1
    assert f["r2"].iloc[35]
    assert not candle_rules.flags(df, pd.Series(1, index=d))["r2"].any()   # not in an uptrend


def test_adjust_buys_keeps_defensives_during_a_shock(monkeypatch):
    from stockguide import config
    cand = pd.DataFrame({"symbol": ["BANK", "MINE", "FOOD"]})
    monkeypatch.setattr(macro, "rule1_today", lambda m, s: {"FOOD"})
    monkeypatch.setattr(macro, "defensive", lambda m: {"MINE", "FOOD"})
    monkeypatch.setattr(macro, "status", lambda m: {"shock": True})
    monkeypatch.setattr(config, "SHOCK_MODE", "keep_defensive")
    assert macro.adjust_buys("ph", cand)["symbol"].tolist() == ["MINE"]
    monkeypatch.setattr(config, "SHOCK_MODE", "sell_all")
    assert macro.adjust_buys("ph", cand).empty
    monkeypatch.setattr(macro, "status", lambda m: {"shock": False})
    assert macro.adjust_buys("ph", cand)["symbol"].tolist() == ["BANK", "MINE"]
    assert macro.adjust_buys("us", cand)["symbol"].tolist() == ["BANK", "MINE", "FOOD"]


def test_plan_blend_rebalances_each_january():
    from stockguide import plan
    d = pd.date_range("2020-01-03", periods=120, freq="W-FRI")
    ph = pd.Series(1.0, index=d)                       # flat
    us = pd.Series(np.linspace(1, 2, len(d)), index=d) # doubles
    half = plan._blend(ph, us, 0.5)
    assert half.iloc[0] == 1.0
    assert 1.0 < half.iloc[-1] < plan._blend(ph, us, 1.0).iloc[-1]
    assert plan._blend(ph, us, 0.0).iloc[-1] == 1.0
