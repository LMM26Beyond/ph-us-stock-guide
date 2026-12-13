import pandas as pd
import pytest

from stockguide import backtest as b


@pytest.mark.parametrize("price,lot", [(0.005, 1_000_000), (0.03, 100_000), (0.2, 10_000),
                                       (2.5, 1_000), (24.65, 100), (143.5, 10), (852.0, 10), (1200.0, 5)])
def test_board_lot(price, lot):
    assert b.board_lot(price) == lot


def test_ph_costs():
    c = b.COSTS["ph"]
    # P100,000 buy: 0.25% commission + 12% VAT = 280, fees 15, slippage 200.
    assert c.buy(100_000) == pytest.approx(280 + 15 + 200)
    # Sells add the 0.6% stock transaction tax.
    assert c.sell(100_000) == pytest.approx(280 + 15 + 200 + 600)
    # Minimum commission of P20 applies to small trades.
    assert c.buy(1_000) == pytest.approx(20 * 1.12 + 1_000 * (0.00015 + 0.002))


def test_simulate_buys_in_lots_and_sells_on_score():
    days = pd.bdate_range("2020-01-01", periods=60)
    px = {k: pd.DataFrame({"AAA": 10.0, "BBB": 20.0}, index=days) for k in ("open", "close", "atr")}
    me1, me2 = days[10], days[40]
    row = dict(liquid=True, sma200=5.0, sma50=9.5, rsi14=55.0, value20=1e8, atr14=0.2)
    scores = pd.DataFrame([
        {"date": me1, "symbol": "AAA", "score": 80, "close": 10.0, **row},
        {"date": me1, "symbol": "BBB", "score": 75, "close": 20.0, **row},
        {"date": me2, "symbol": "AAA", "score": 40, "close": 10.0, **row},   # drops below 60: sell
        {"date": me2, "symbol": "BBB", "score": 75, "close": 20.0, **row},
    ])
    regime = pd.Series({me1: "Downtrend", me2: "Downtrend"})
    eq, trades = b.simulate("ph", scores, regime, px, b.Rules(slots=2), 100_000, me1)
    assert list(trades["symbol"]) == ["AAA"] and trades["why"].iloc[0] == "score"
    # Flat prices: the only change in equity is trading costs.
    assert 97_000 < eq.iloc[-1] < 100_000


def test_fundamentals_filters():
    g = pd.DataFrame({"earnings_yield": [0.05, -0.02, float("nan"), 0.02], "roe": [0.2, 0.3, 0.2, 0.05]})
    ok = lambda **kw: b._fundamentals_ok(g, b.Rules(**kw)).tolist()
    assert ok() == [True] * 4
    assert ok(profitable=True) == [True, False, False, True]
    assert ok(min_roe=0.15) == [True, True, True, False]
    assert ok(max_pe=25) == [True, False, False, False]   # P/E 20 passes, 50 does not


def test_app_rules_trend_filters():
    import pandas as pd
    from stockguide import backtest
    g = pd.DataFrame([dict(symbol=s, close=10.0, liquid=True, score=80, rsi14=60, value20=1e8, sma200=8.0,
                           sma50=sma50, hi52=hi52, atr14=0.2) for s, sma50, hi52 in
                      [("OK", 9.5, 11.0), ("BELOW50", 10.5, 11.0), ("FAR", 9.5, 13.0)]])
    assert backtest.candidates(g, backtest.app_rules("ph"))["symbol"].tolist() == ["OK"]
    assert len(backtest.candidates(g, backtest.app_rules("us"))) == 3
