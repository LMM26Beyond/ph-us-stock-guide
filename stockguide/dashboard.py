"""Data for the web dashboard (site/index.html, published to GitHub Pages).

analyze() writes reports/dashboard_<market>.json and the candle outlook pages in
data/web/; build() copies the page and the JSON files into site/ for the Pages deploy.
"""
import json
import shutil
from pathlib import Path

import pandas as pd

from . import backtest, macro, storage, track
from .config import BENCHMARK, DATA_DIR, REPORTS_DIR, ROOT

WEB = Path(__file__).with_name("web")   # the page, app manifest and icons
SPARK_DAYS = 126   # about six months


def _num(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def _rows(market: str, df: pd.DataFrame) -> list:
    out = []
    for r in df.itertuples():
        closes = storage.load(market, r.symbol)["close"].tail(SPARK_DAYS)
        out.append({
            "symbol": r.symbol, "name": r.name, "close": _num(r.close), "score": _num(r.score, 0),
            "ret3m": _num(r.ret3m), "ret12m": _num(r.ret12m), "rsi": _num(r.rsi14, 0),
            "pe": _num(1 / r.earnings_yield, 1) if r.earnings_yield and r.earnings_yield > 0 else None,
            "loss": bool(pd.notna(r.earnings_yield) and r.earnings_yield <= 0),
            "roe": _num(r.roe), "div_yield": _num(r.div_yield),
            "min_buy": _num(backtest.board_lot(r.close) * r.close, 0) if market == "ph" else None,
            "spark": [_num(c, 4) for c in closes],
        })
    return out


def _weekly(s: pd.Series) -> pd.Series:
    return s.resample("W-FRI").last().dropna()


REPLAY_MONTHS = 36


def _replay(bt: dict) -> dict:
    """The back-test's last REPLAY_MONTHS month-ends: holdings, orders and the account's growth."""
    log = bt["log"][-REPLAY_MONTHS:]
    if not log:
        return {}
    res = bt["results"]
    rules, index = res["Current rules"][0], res["Hold the index"][0]
    t0 = log[0]["date"]
    r, i = rules[rules.index >= t0], index[index.index >= t0]
    eq = pd.DataFrame({"rules": _weekly(r / r.iloc[0]), "index": _weekly(i / i.iloc[0])})
    frames = []
    for e in log:
        d = e["date"]
        value = e["cash"] + sum(sh * c for _, c, _, sh in e["pos"].values() if pd.notna(c))
        frames.append({
            "date": f"{d:%Y-%m-%d}", "rules": _num(rules.asof(d) / r.iloc[0]), "index": _num(index.asof(d) / i.iloc[0]),
            "pos": [[s, _num(en), _num(c), _num(sc, 0), _num(sh * c / value if value and pd.notna(c) else 0)]
                    for s, (en, c, sc, sh) in e["pos"].items()],
            "sell": list(e["sell"]), "buy": e["buy"]})
    return {"frames": frames, "chart": {"dates": [f"{d:%Y-%m-%d}" for d in eq.index],
                                        "rules": [_num(x) for x in eq["rules"]], "index": [_num(x) for x in eq["index"]]}}


def _scorecard(market: str, bt: dict, ol: dict | None) -> dict:
    """How the signals did lately: last month-end's buy and avoid lists since then, and the
    candle calls whose 10 days ended in the last 30 trading days."""
    s, close = bt["scores"], bt["close"].ffill()
    res = bt["results"]["Hold the index"][0]
    latest = s["date"].max()
    past = s[s["date"].dt.to_period("M") < latest.to_period("M")]
    out = {}
    if not past.empty:
        d = past["date"].max()
        g = past[past["date"] == d]
        liq = g[g["liquid"]]
        idx = res.iloc[-1] / res.asof(d) - 1
        out = {"since": f"{d:%Y-%m-%d}", "index": _num(idx)}
        for k, picks in (("buy", backtest.candidates(liq, backtest.app_rules(market)).head(20)),
                         ("avoid", liq[liq["score"] <= 25].sort_values("score").head(20))):
            syms = [x for x in picks["symbol"] if x in close]
            if not syms:
                continue
            ret = close[syms].iloc[-1] / close[syms].asof(d) - 1
            out[k] = {"n": len(syms), "rose": _num((ret > 0).mean()), "avg": _num(ret.mean()),
                      "beat": _num((ret > idx).mean())}
    if ol and ol.get("validation", {}).get("recent"):
        out["candles"] = ol["validation"]["recent"]
        out["candles_reliable"] = ol.get("reliable")
    return out


def write(market: str, bench: pd.DataFrame, today: pd.DataFrame, regime: tuple, buys: pd.DataFrame,
          avoid: pd.DataFrame, bt: dict, alerts: list, ol: dict | None = None) -> None:
    state, advice, breadth = regime
    b = bench.iloc[-1]
    idx = bench[bench.index >= bench.index[-1] - pd.DateOffset(years=3)]
    res = bt["results"]
    name = backtest.APP_STRATEGY.get(market, "Current rules")
    name = name if name in res else "Current rules"
    rules, index = res[name][0], res["Hold the index"][0]
    eq = pd.DataFrame({"rules": _weekly(rules / rules.iloc[0]), "index": _weekly(index / index.iloc[0])})
    data = {
        "market": market, "date": f"{bench.index[-1]:%Y-%m-%d}", "index_name": BENCHMARK[market],
        "state": state, "advice": advice, "breadth": _num(breadth),
        "index": {"close": _num(b["close"], 2), "vs50": _num(b["close"] / b["sma50"] - 1),
                  "vs200": _num(b["close"] / b["sma200"] - 1), "ret1m": _num(b["ret1m"]),
                  "ret3m": _num(b["ret3m"]), "ret12m": _num(b["ret12m"])},
        "index_chart": {"dates": [f"{d:%Y-%m-%d}" for d in idx.index],
                        "close": [_num(x, 2) for x in idx["close"]],
                        "sma200": [_num(x, 2) for x in idx["sma200"]]},
        "buys": _rows(market, buys), "avoid": _rows(market, avoid),
        "slots": backtest.SLOTS[market],
        "backtest": {"name": name, "dates": [f"{d:%Y-%m-%d}" for d in eq.index],
                     "rules": [_num(x) for x in eq["rules"]], "index": [_num(x) for x in eq["index"]],
                     "rules_stats": {k: _num(v) for k, v in backtest.stats(rules).items()},
                     "index_stats": {k: _num(v) for k, v in backtest.stats(index).items()}},
        "alerts": alerts,
        "shock": macro.status(market),
        "replay": _replay(bt), "scorecard": _scorecard(market, bt, ol), "track": track.summary(market),
    }
    REPORTS_DIR.mkdir(exist_ok=True)
    (REPORTS_DIR / f"dashboard_{market}.json").write_text(json.dumps(data, separators=(",", ":")))


def build(out_dir: Path | None = None) -> Path:
    """Put the page and the latest data together for publishing."""
    out = out_dir or ROOT / "site"
    out.mkdir(parents=True, exist_ok=True)
    for f in WEB.iterdir():
        shutil.copy(f, out / f.name)
    for p in REPORTS_DIR.glob("dashboard_*.json"):
        shutil.copy(p, out / p.name)
    web = DATA_DIR / "web"   # candle outlook: outlook_<market>.json and stocks/<market>/<symbol>.json
    if web.exists():
        shutil.copytree(web, out, dirs_exist_ok=True)
    return out
