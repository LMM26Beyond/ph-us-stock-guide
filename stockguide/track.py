"""Track record: a paper account that follows the guide's rules from its start date onward.

Unlike the back-test, nothing here can be tuned after the fact: each run only adds
the day's prices to an account whose earlier trades are already written down.
The account is kept in reports/track_<market>.json (committed with the reports).

The rules are the back-test's:
- On the first run the account buys the current buy candidates, so it starts
  invested instead of waiting for a month-end.
- On each month-end (last weekday), holdings scoring below the sell line are sold
  and free slots are filled with the top candidates.
- Orders fill at the next trading day's open, with the same costs and PSE board
  lots as the back-test, in equal amounts (account value / slots).
"""
import json

import numpy as np
import pandas as pd

from . import alerts, backtest, macro, storage
from .config import REPORTS_DIR


def path(market: str):
    return REPORTS_DIR / f"track_{market}.json"


def load(market: str) -> dict | None:
    p = path(market)
    return json.loads(p.read_text()) if p.exists() else None


def _next_open(market: str, sym: str, after: str):
    """The first open after the given day, with its date, or None if there is none yet."""
    df = storage.load(market, sym)
    df = df[df.index > pd.Timestamp(after)].dropna(subset=["open"])
    if df.empty:
        return None
    return f"{df.index[0]:%Y-%m-%d}", float(df["open"].iloc[0])


def _last_close(market: str, sym: str, day: pd.Timestamp):
    c = storage.load(market, sym)["close"]
    c = c[c.index <= day].dropna()
    return float(c.iloc[-1]) if len(c) else None


def _fill(market: str, acct: dict, day: pd.Timestamp) -> list:
    """Fill the orders placed on an earlier run at the open after that run's day."""
    o = acct.get("orders")
    if not o:
        return []
    costs, lots, lines = backtest.COSTS[market], market == "ph", []
    cur = "₱" if market == "ph" else "$"
    left_sell = {}
    for sym, why in o["sell"].items():
        f = _next_open(market, sym, o["date"])
        if f is None or pd.Timestamp(f[0]) > day:
            left_sell[sym] = why
            continue
        q = acct["pos"].pop(sym)
        value = q["shares"] * f[1]
        fee = costs.sell(value)
        acct["cash"] += value - fee
        ret = (value - fee) / q["cost"] - 1
        acct["trades"].append({"symbol": sym, "bought": q["date"], "sold": f[0], "entry": q["entry"],
                               "exit": f[1], "return": round(ret, 4), "why": why})
        lines.append(f"Paper account sold {sym} at {cur}{f[1]:,.2f} ({100 * ret:+.1f}%).")
    left_buy = []
    if o["buy"] and not left_sell:   # buy once the sales have gone through
        held = sum(q["shares"] * (_last_close(market, s, day) or q["entry"]) for s, q in acct["pos"].items())
        target = (acct["cash"] + held) / acct["slots"]
        for sym in o["buy"]:
            if sym in acct["pos"] or len(acct["pos"]) >= acct["slots"]:
                continue
            f = _next_open(market, sym, o["date"])
            if f is None or pd.Timestamp(f[0]) > day:
                left_buy.append(sym)
                continue
            p = f[1]
            lot = backtest.board_lot(p) if lots else 1
            per_share = p * (1 + costs.commission * (1 + costs.vat) + costs.fees + costs.slippage)
            shares = int(min(target, acct["cash"]) / per_share / lot) * lot
            if shares <= 0:
                continue
            value = shares * p
            fee = costs.buy(value)
            if value + fee > acct["cash"]:
                continue
            acct["cash"] -= value + fee
            acct["pos"][sym] = {"shares": shares, "entry": p, "cost": value + fee, "date": f[0]}
            lines.append(f"Paper account bought {shares:,} {sym} at {cur}{p:,.2f}.")
    else:
        left_buy = list(o["buy"])
    acct["orders"] = {"date": o["date"], "sell": left_sell, "buy": left_buy} if left_sell or left_buy else None
    return lines


def run(market: str, day: pd.Timestamp, today: pd.DataFrame, index_close: float) -> list:
    """Bring the paper account up to this day's data. Returns lines for the alerts."""
    acct = load(market)
    d = f"{day:%Y-%m-%d}"
    rules = backtest.app_rules(market)
    if acct and acct["equity"] and acct["equity"][-1][0] >= d:
        return []   # already run on this day's data
    lines = []
    if acct is None:
        acct = {"start": d, "capital": backtest.CAPITAL[market], "cash": float(backtest.CAPITAL[market]),
                "slots": rules.slots, "pos": {}, "orders": None, "trades": [], "equity": []}
        first = True
    else:
        first = False
        lines += _fill(market, acct, day)
    score = today.set_index("symbol")["score"]
    # Value the account at today's closes.
    held = 0.0
    for s, q in acct["pos"].items():
        c = _last_close(market, s, day)
        q["close"] = c if c is not None else q.get("close", q["entry"])
        q["score"] = None if pd.isna(score.get(s, np.nan)) else round(float(score[s]), 0)
        held += q["shares"] * q["close"]
    value = acct["cash"] + held
    acct["equity"].append([d, round(value, 2), round(float(index_close), 2)])
    # New orders, filled at the next open.
    if (first or alerts.is_month_end(day)) and not acct["orders"]:
        sell = {s: "score" for s, q in acct["pos"].items() if q["score"] is None or q["score"] < rules.sell_below}
        free = rules.slots - (len(acct["pos"]) - len(sell))
        liq = today[today["liquid"]]
        cand = macro.adjust_buys(market, backtest.candidates(liq, rules))   # the app's buy list
        buy = [s for s in cand["symbol"] if s not in acct["pos"]][:max(0, free)]
        if sell or buy:
            acct["orders"] = {"date": d, "sell": sell, "buy": buy}
            if first:
                lines.append(f"Paper account started with {'₱' if market == 'ph' else '$'}{acct['capital']:,}: "
                             f"buying {', '.join(buy) or 'nothing'} at the next open.")
            else:
                if sell:
                    lines.append(f"Paper account sells {', '.join(sell)} at the next open (score below "
                                 f"{rules.sell_below:.0f}).")
                if buy:
                    lines.append(f"Paper account buys {', '.join(buy)} at the next open.")
    REPORTS_DIR.mkdir(exist_ok=True)
    path(market).write_text(json.dumps(acct, indent=1))
    return lines


def summary(market: str) -> dict | None:
    """What the app shows: value, return against the index, holdings and trades."""
    acct = load(market)
    if not acct or not acct["equity"]:
        return None
    eq = acct["equity"]
    first, last = eq[0], eq[-1]
    tr = acct["trades"]
    return {
        "start": acct["start"], "capital": acct["capital"], "value": last[1], "date": last[0],
        "ret": last[1] / acct["capital"] - 1, "index_ret": last[2] / first[2] - 1,
        "win_rate": (sum(t["return"] > 0 for t in tr) / len(tr)) if tr else None, "closed": len(tr),
        "pos": [{"symbol": s, "shares": q["shares"], "entry": q["entry"], "close": q.get("close"),
                 "score": q.get("score"), "date": q["date"]} for s, q in acct["pos"].items()],
        "trades": tr[-20:][::-1], "orders": acct["orders"],
        "equity": {"dates": [e[0] for e in eq], "value": [round(e[1] / acct["capital"], 4) for e in eq],
                   "index": [round(e[2] / first[2], 4) for e in eq]},
    }
