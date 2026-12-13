"""The money plan: how to split pesos between PSE and US stocks.

Combines the two markets' back-tests (weekly growth from reports/dashboard_<m>.json),
converting the US one to pesos with USD/PHP, and rebalancing back to the target
split every January. Writes reports/plan.md and reports/dashboard_plan.json for the app.
"""
import json

import numpy as np
import pandas as pd

from . import macro
from .config import REPORTS_DIR

US_SHARE = 0.5                     # the plan's split: half PSE, half US
SHARES = (0.0, 0.25, 0.5, 0.75, 1.0)
EXAMPLE = 100_000                  # pesos, for the worked example


def _series(market: str):
    p = REPORTS_DIR / f"dashboard_{market}.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    bt = d["backtest"]
    idx = pd.to_datetime(bt["dates"])
    return (pd.Series(bt["rules"], idx, dtype=float), pd.Series(bt["index"], idx, dtype=float),
            d.get("slots"))


def _blend(ph: pd.Series, us: pd.Series, w: float) -> pd.Series:
    pr, ur = ph.pct_change().fillna(0), us.pct_change().fillna(0)
    a, b, last, out = 1 - w, w, None, []
    for t in ph.index:
        a *= 1 + pr[t]
        b *= 1 + ur[t]
        if last is not None and t.year != last.year:   # back to the target split each January
            a, b = (a + b) * (1 - w), (a + b) * w
        last = t
        out.append(a + b)
    return pd.Series(out, ph.index)


def _stats(e: pd.Series) -> dict:
    years = (e.index[-1] - e.index[0]).days / 365.25
    r = e.pct_change().dropna()
    this = e[e.index.year == e.index[-1].year]
    before = e[e.index.year < e.index[-1].year]
    return {"cagr": (e.iloc[-1] / e.iloc[0]) ** (1 / years) - 1,
            "max_dd": float((e / e.cummax() - 1).min()),
            "sharpe": float(r.mean() / r.std() * np.sqrt(52)) if r.std() > 0 else None,
            "this_year": float(this.iloc[-1] / before.iloc[-1] - 1) if len(before) and len(this) else None}


def build() -> dict | None:
    got = {m: _series(m) for m in ("ph", "us")}
    fx = macro.load("USDPHP")
    if any(v is None for v in got.values()) or fx.empty:
        return None
    fx = fx[fx.pct_change().abs() < 0.05]
    ph, psei, _ = got["ph"]
    us, spx, us_slots = got["us"]
    days = ph.index.intersection(us.index)
    if len(days) < 104:
        return None
    rate = fx.reindex(fx.index.union(days)).ffill().reindex(days)
    norm = lambda s: s / s.iloc[0]
    ph, psei = norm(ph[days]), norm(psei[days])
    us_php, spx_php = norm(us[days] * rate), norm(spx[days] * rate)
    label = lambda w: ("PSE picks only" if w == 0 else "US picks only" if w == 1 else
                       f"PSE {100 * (1 - w):.0f} / US {100 * w:.0f}")
    rows = [{"name": label(w), "us_share": w, "plan": w == US_SHARE, "eq": _blend(ph, us_php, w)} for w in SHARES]
    rows += [{"name": "PSE 50 / S&P 500 fund 50", "us_share": 0.5, "plan": False, "eq": _blend(ph, spx_php, 0.5)},
             {"name": "PSEi only", "us_share": 0.0, "plan": False, "eq": psei},
             {"name": "S&P 500 only", "us_share": 1.0, "plan": False, "eq": spx_php}]
    for r in rows:
        r.update(_stats(r["eq"]))
    usd = EXAMPLE * US_SHARE / rate.iloc[-1]
    return {"start": f"{days[0]:%Y-%m-%d}", "end": f"{days[-1]:%Y-%m-%d}",
            "us_share": US_SHARE, "example": EXAMPLE, "usdphp": float(rate.iloc[-1]),
            "usdphp_start": float(rate.iloc[0]), "us_slots": us_slots, "us_usd": usd,
            "rows": rows}


def to_markdown(p: dict) -> str:
    pct = lambda x: "–" if x is None or pd.isna(x) else f"{100 * x:+.1f}%"
    half = p["example"] * p["us_share"]
    L = ["# Money plan: PSE and US", "",
         f"Split the money **{100 * (1 - p['us_share']):.0f}% PSE, {100 * p['us_share']:.0f}% US**, "
         "and move it back to that split each January. US stocks earned more in the back-test and "
         "gain in pesos when the peso weakens, which is often when the PSE is falling.", "",
         f"With ₱{p['example']:,}: ₱{p['example'] - half:,.0f} for the PSE list (10 stocks, ₱{(p['example'] - half) / 10:,.0f} "
         f"each) and ₱{half:,.0f} (about ${p['us_usd']:,.0f} at {p['usdphp']:.2f}) for US stocks. "
         f"The US list holds up to {p['us_slots']} stocks, about ${p['us_usd'] / max(p['us_slots'] or 1, 1):,.0f} each: "
         "that needs a broker with fractional shares. Without one, buy an S&P 500 index fund for the US half.", "",
         f"## Back-test in pesos, {p['start'][:7]} to {p['end'][:7]}", "",
         "| Plan | Yearly | Worst drop | Sharpe | This year |", "|---|---:|---:|---:|---:|"]
    for r in p["rows"]:
        L.append(f"| {r['name']} | {pct(r['cagr'])} | {pct(r['max_dd'])} | "
                 f"{'–' if r['sharpe'] is None else f'{r['sharpe']:.2f}'} | {pct(r['this_year'])} |")
    L += ["", f"The peso went from {p['usdphp_start']:.2f} to {p['usdphp']:.2f} per dollar over this "
          "period, which adds to the US results. The US back-test includes only companies still "
          "listed today, so it flatters the US picks; the S&P 500 rows have no such bias. Dividends "
          "are left out everywhere. A past result does not promise a future one."]
    return "\n".join(L) + "\n"


def write() -> dict | None:
    p = build()
    if p is None:
        print("  plan: needs both markets' dashboards and USD/PHP; skipped")
        return None
    REPORTS_DIR.mkdir(exist_ok=True)
    (REPORTS_DIR / "plan.md").write_text(to_markdown(p))
    js = {k: v for k, v in p.items() if k != "rows"}
    js["rows"] = [{"name": r["name"], "us_share": r["us_share"], "plan": r["plan"],
                   **{k: (None if r[k] is None else round(float(r[k]), 4)) for k in ("cagr", "max_dd", "sharpe", "this_year")}}
                  for r in p["rows"]]
    (REPORTS_DIR / "dashboard_plan.json").write_text(json.dumps(js, separators=(",", ":")))
    print("  wrote reports/plan.md")
    return p
