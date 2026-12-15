"""Outside shocks: the "sell everything" rule.

The PSEi's worst falls came from events outside the market: wars and oil
spikes, financial crises, pandemics, coups and scandals, a sliding peso and
sharp US rate rises (see the "What moves the PSEi" doc). This module watches
for them every day in two ways:

- Market gauges, with full price history, so the rule can be back-tested:
  oil (Brent), the peso (USD/PHP), US fear (VIX) and the US 10-year yield.
- News headlines (Google News and local business feeds), matched against
  keyword lists for each kind of shock. Headlines have no usable history, so
  they only warn; they are shown in the app but not used in the back-test.

A gauge firing is the "cause". The rule says sell everything when a cause is
present and the PSEi confirms it (it closes below its 50-day average), and
buy again once every gauge has been quiet for CLEAR_DAYS trading days and the
PSEi is back above its 50-day average.

The thresholds are judgement calls, picked once on data up to 2022 (see
backtest.TUNED_UNTIL) and then checked on 2023 onward.
"""
import re
import time
from datetime import date, timedelta
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree

import numpy as np
import pandas as pd

from . import storage
from .config import DATA_DIR

# Yahoo symbols for the gauges (VIX is already kept with the US indexes).
SERIES = {"BRENT": "BZ=F", "USDPHP": "PHP=X", "US10Y": "^TNX"}

# Gauge thresholds (judgement calls, see the module note).
OIL_RISE, OIL_DAYS = 0.25, 40          # Brent up 25%+ in 40 trading days
PESO_RISE, PESO_DAYS = 0.03, 60        # USD/PHP up 3%+ in 60 days, near its 1-year high
VIX_LEVEL = 30                         # US fear index at 30 or more
RATE_RISE, RATE_DAYS = 1.0, 120        # US 10-year yield up 1 point+ in 120 days
CLEAR_DAYS = 10                        # quiet days before buying again
CONFIRM_MA = 50                        # PSEi below this moving average confirms the shock

GAUGE_LABEL = {
    "oil": "Oil spike (Brent up 25%+ in 2 months)",
    "peso": "Peso slide (USD/PHP up 3%+ in 3 months, near its 1-year high)",
    "fear": "Global fear (VIX 30+)",
    "rates": "US rates jump (10-year yield up 1 point+ in 6 months)",
}

# News: keyword patterns per kind of shock. A headline counts once, for its first match.
NEWS_FEEDS = [
    "https://news.google.com/rss/search?q=Philippines+economy+OR+PSEi+OR+peso&hl=en-PH&gl=PH&ceid=PH:en",
    "https://news.google.com/rss/headlines/section/topic/WORLD?hl=en-PH&gl=PH&ceid=PH:en",
    "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-PH&gl=PH&ceid=PH:en",
    "https://www.bworldonline.com/feed/",
    "https://business.inquirer.net/feed",
]
NEWS_KEYWORDS = {
    "war": r"\b(war|invasion|invades?|airstrikes?|missile (strike|attack)s?|troops (enter|cross)|"
           r"declares? war|military clash|water cannon|rammed|blockade)\b",
    "oil": r"\b(oil (prices? )?(soar|surge|spike|jump|skyrocket)s?|brent (soars|surges|jumps|tops)|"
           r"oil shock|fuel price hike)\b",
    "crisis": r"\b(financial crisis|bank (run|collapse|failure)s?|debt crisis|defaults? on|"
              r"market crash|stocks? (crash|plunge|rout)s?|recession)\b",
    "pandemic": r"\b(pandemic|outbreak|lockdowns?|quarantine|new variant|state of (public health )?emergency)\b",
    "politics": r"\b(coup|martial law|impeach(ment|ed)?|people power|ouster|plunder|"
                r"corruption scandal|mass protests?|snap election)\b",
    "peso": r"\b(peso (slumps?|plunges?|sinks?|hits record low|weakens past)|record[- ]low peso)\b",
    "rates": r"\b((fed|bsp|central bank) (hikes?|raises?) (rates?|interest)|emergency rate hike|"
             r"bond yields? (soar|surge|spike)s?)\b",
}
NEWS_ALERT = 3   # headlines of one kind in the last 2 days that make a warning


def path(name: str):
    return storage.path_for("macro", name, "series")


def load(name: str) -> pd.Series:
    if name == "VIX":
        df = storage.load("us", "VIX", "indexes")
    else:
        df = storage.load("macro", name, "series")
    return df["close"]


def update() -> None:
    """Download new gauge values and today's headlines."""
    from .sources import yahoo
    for name, ysym in SERIES.items():
        last = storage.last_date("macro", name, "series")
        start = "2000-01-01" if last is None else (last - timedelta(days=7)).date().isoformat()
        got = yahoo.download([ysym], start=start)
        n = storage.merge_save("macro", name, got.get(ysym), "series")
        print(f"  {name} ({ysym}): {n} new days")
    try:
        n = update_news()
        print(f"  news: {n} new headlines")
    except Exception as e:  # headlines are a bonus; never stop the update
        print(f"  news failed: {e!r}")


# ---- News ---------------------------------------------------------------------

NEWS_FILE = DATA_DIR / "macro" / "news.csv"


def classify(title: str) -> str | None:
    t = title.lower()
    for kind, pat in NEWS_KEYWORDS.items():
        if re.search(pat, t):
            return kind
    return None


def fetch_news() -> pd.DataFrame:
    from .sources.http import request
    rows = []
    for url in NEWS_FEEDS:
        try:
            root = ElementTree.fromstring(request("GET", url, tries=2).content)
        except Exception as e:
            print(f"  feed failed ({url.split('/')[2]}): {e!r}")
            continue
        for item in root.iter("item"):
            title = (item.findtext("title") or "").strip()
            when = item.findtext("pubDate")
            try:
                d = parsedate_to_datetime(when).date() if when else date.today()
            except (TypeError, ValueError):
                d = date.today()
            src = item.findtext("source") or url.split("/")[2]
            rows.append({"date": pd.Timestamp(d), "source": src.strip(), "title": title,
                         "link": (item.findtext("link") or "").strip()})
        time.sleep(1)
    df = pd.DataFrame(rows, columns=["date", "source", "title", "link"])
    df["kind"] = df["title"].map(classify)
    return df


def update_news() -> int:
    new = fetch_news()
    old = load_news()
    before = len(old)
    df = pd.concat([old, new]) if before else new
    df = df.drop_duplicates(subset=["title"], keep="first").sort_values("date")
    # Keep a year of headlines: enough for the app, small enough for the data file.
    df = df[df["date"] >= pd.Timestamp(date.today() - timedelta(days=365))]
    NEWS_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(NEWS_FILE, index=False)
    return len(df) - before


def load_news() -> pd.DataFrame:
    if not NEWS_FILE.exists():
        return pd.DataFrame(columns=["date", "source", "title", "link", "kind"])
    return pd.read_csv(NEWS_FILE, parse_dates=["date"], keep_default_na=False).replace({"kind": {"": None}})


def news_alerts(asof=None, days: int = 2) -> dict:
    """{kind: [headlines]} for kinds with NEWS_ALERT+ matching headlines lately."""
    df = load_news()
    if df.empty:
        return {}
    asof = pd.Timestamp(asof or df["date"].max())
    recent = df[(df["date"] > asof - pd.Timedelta(days=days)) & (df["date"] <= asof) & df["kind"].notna()]
    out = {}
    for kind, g in recent.groupby("kind"):
        if len(g) >= NEWS_ALERT:
            out[kind] = g.sort_values("date", ascending=False)[["date", "source", "title", "link"]].head(5)
    return out


# ---- Gauges and the shock state ------------------------------------------------

def gauges(days: pd.DatetimeIndex | None = None) -> pd.DataFrame:
    """One column per gauge, True on days it fires (known at that day's close)."""
    cols = {}
    oil = load("BRENT")
    if len(oil):
        cols["oil"] = oil / oil.shift(OIL_DAYS) - 1 >= OIL_RISE
    php = load("USDPHP")
    if len(php):
        php = php[php.pct_change().abs() < 0.05]   # drop bad ticks
        cols["peso"] = ((php / php.shift(PESO_DAYS) - 1 >= PESO_RISE)
                        & (php >= 0.99 * php.rolling(252, min_periods=120).max()))
    vix = load("VIX")
    if len(vix):
        cols["fear"] = vix >= VIX_LEVEL
    ty = load("US10Y")
    if len(ty):
        cols["rates"] = ty - ty.shift(RATE_DAYS) >= RATE_RISE
    g = pd.DataFrame(cols).fillna(False).astype(bool)
    if days is not None:
        # Gauges trade on other calendars: carry each one forward to PSE days.
        g = g.reindex(g.index.union(days)).ffill().fillna(False).astype(bool).reindex(days)
    return g


def shock_state(index: pd.DataFrame, gauge: pd.DataFrame | None = None, confirm: bool = True,
                clear_days: int = CLEAR_DAYS, confirm_ma: int = CONFIRM_MA) -> pd.DataFrame:
    """Day by day: is the sell-everything rule on?

    index: the PSEi (needs 'close'). Returns columns cause (any gauge on),
    causes (names), shock (rule on: hold nothing) and event ('sell' / 'buy'
    on the days the rule switches)."""
    days = index.index
    g = gauges(days) if gauge is None else gauge.reindex(days).fillna(False).astype(bool)
    cause = g.any(axis=1)
    ma = index["close"].rolling(confirm_ma, min_periods=int(confirm_ma * 0.8)).mean()
    weak = index["close"] < ma
    quiet = (~cause).astype(int).groupby(cause.cumsum()).cumsum()   # days since a gauge last fired
    on, state, events = [], False, []
    for d in days:
        ev = ""
        if not state and cause[d] and (weak[d] or not confirm):
            state, ev = True, "sell"
        elif state and quiet[d] >= clear_days and not weak[d]:
            state, ev = False, "buy"
        on.append(state)
        events.append(ev)
    names = g.apply(lambda r: ", ".join(c for c in g.columns if r[c]), axis=1)
    return pd.DataFrame({"cause": cause, "causes": names, "shock": on, "event": events}, index=days)


def episodes(state: pd.DataFrame, index: pd.DataFrame) -> pd.DataFrame:
    """Each sell-everything spell: dates, causes and what the PSEi did meanwhile."""
    rows, start, why = [], None, set()
    for d, r in state.iterrows():
        if r["event"] == "sell":
            start, why = d, set()
        if start is not None and r["causes"]:
            why |= set(r["causes"].split(", "))
        if r["event"] == "buy" and start is not None:
            rows.append((start, d, why))
            start = None
    if start is not None:
        rows.append((start, None, why))
    c = index["close"]
    out = []
    for s, e, why in rows:
        end = e if e is not None else c.index[-1]
        out.append({"sell": s, "buy": e, "causes": ", ".join(sorted(why)),
                    "psei_change": c[end] / c[s] - 1,
                    "worst_after_sell": c[s:end].min() / c[s] - 1})
    return pd.DataFrame(out)


def today(index: pd.DataFrame) -> dict:
    """What the rule says now, for the app and the report."""
    from .config import SHOCK_MODE
    st = shock_state(index)
    last = st.iloc[-1]
    since = st.index[st["event"] != ""]
    alerts = news_alerts()
    fired = st.index[st["cause"]]
    calm = int((st.index > fired[-1]).sum()) if len(fired) else None
    if last["shock"]:
        why = ("; ".join(GAUGE_LABEL[c] for c in last["causes"].split(", ") if c) + "." if last["causes"] else
               f"The gauges have been calm for {calm} trading day{'s' if calm != 1 else ''}; the rule "
               f"clears after {CLEAR_DAYS} calm days with the PSEi back above its 50-day average.")
        advice = {"warn": "Warning: in past shocks most stocks fell. The tested setting keeps "
                          "following the lists (selling everything earned less), but expect bigger swings.",
                  "keep_defensive": "Sell everything except mining, power and food stocks, and park the "
                                    "cash in a money-market fund or T-bills while you wait.",
                  "sell_all": "Sell everything and park the cash in a money-market fund or T-bills "
                              "until the shock clears."}[SHOCK_MODE] + " " + why
    elif alerts:
        advice = ("Headlines warn of an outside shock; the market gauges don't confirm it yet. "
                  "Hold, but be careful adding.")
    else:
        advice = "No outside shock: follow the buy and sell lists."
    return {
        "date": f"{st.index[-1]:%Y-%m-%d}",
        "shock": bool(last["shock"]),
        "causes": [GAUGE_LABEL[c] for c in last["causes"].split(", ") if c],
        "since": f"{since[-1]:%Y-%m-%d}" if len(since) else None,
        "last_event": st.loc[since[-1], "event"] if len(since) else None,
        "news": {k: v.assign(date=v["date"].dt.strftime("%Y-%m-%d")).to_dict("records")
                 for k, v in alerts.items()},
        "advice": advice,
        "mode": SHOCK_MODE,
        "calm_days": calm,
    }


# ---- The PSE buy list under the rule --------------------------------------------

def defensive(market: str) -> set:
    from .config import DEFENSIVE
    p = DATA_DIR / market / "universe.csv"
    if market != "ph" or not p.exists():
        return set()
    u = pd.read_csv(p, dtype=str, keep_default_na=False)
    return set(u.loc[u["subsector"].str.contains("|".join(DEFENSIVE)), "symbol"])


_status = {}


def status(market: str) -> dict | None:
    """Today's shock state for the PSE (None for other markets or without gauge data)."""
    if market != "ph":
        return None
    if market not in _status:
        idx = storage.load("ph", "PSEI", "indexes")
        ok = len(idx) > 60 and any(storage.path_for("macro", n, "series").exists() for n in SERIES)
        _status[market] = today(idx) if ok else None
    return _status[market]


def rule1_today(market: str, symbols) -> set:
    """Stocks showing candle Rule 1 (strong close, often a fall next) on their latest day."""
    from . import candle_rules
    if market != "ph":
        return set()
    trend = candle_rules.index_trend(storage.load("ph", "PSEI", "indexes"))
    out = set()
    for s in symbols:
        f = candle_rules.flags(storage.load("ph", s), trend)
        if len(f) and bool(f["r1"].iloc[-1]):
            out.add(s)
    return out


def adjust_buys(market: str, cand: pd.DataFrame) -> pd.DataFrame:
    """Apply Rule 1 (skip today's strong-close stocks) and the shock mode to buy candidates."""
    from .config import SHOCK_MODE
    if market != "ph" or cand.empty:
        return cand
    cand = cand[~cand["symbol"].isin(rule1_today(market, cand["symbol"].head(40)))]
    st = status(market)
    if st and st["shock"]:
        if SHOCK_MODE == "sell_all":
            return cand.head(0)
        if SHOCK_MODE == "keep_defensive":
            return cand[cand["symbol"].isin(defensive(market))]
    return cand
