"""PSE company disclosures: download, sort into kinds, and look up recent filings.

PSE Edge keeps about two years of filings, so the daily update adds the new
ones to data/ph/disclosures.csv and the file grows from there.
"""
from datetime import date, timedelta

import pandas as pd

from .config import DATA_DIR
from .sources import pse_disclosures

FILE = DATA_DIR / "ph" / "disclosures.csv"
START_DAYS = 760

# kind -> words in the PSE Edge template name (lower case); first match wins
KINDS = [
    ("tender_offer", ("tender offer",)),
    ("buyback", ("buy-back", "buyback", "buy back")),
    ("stock_dividend", ("stock dividend", "property dividend")),
    ("cash_dividend", ("cash dividend",)),
    ("acquisition", ("acquisition or disposition", "acquisition", "merger", "consolidation")),
    ("quarterly_report", ("17-q", "quarterly report")),
    ("annual_report", ("17-a", "annual report")),
    ("unusual_move", ("unusual price", "unusual trading")),
    ("reply_to_news", ("clarification of news", "reply to exchange", "reply to inquiry", "news report")),
    ("offering", ("rights offer", "follow-on", "private placement", "issuance of shares", "offering")),
    ("insider", ("beneficial ownership", "23-b", "changes in shareholdings")),
    ("officers", ("change in directors", "officers", "resignation", "appointment")),
    ("briefing", ("analysts' briefing", "analyst briefing", "investors' briefing")),
    ("results", ("press release",)),
    ("material", ("material information",)),
    ("halt", ("trading halt", "suspension", "delisting")),
    ("meeting", ("stockholders' meeting", "annual meeting", "special meeting", "results of")),
]
LABEL = {
    "tender_offer": "Tender offer", "buyback": "Share buy-back", "stock_dividend": "Stock dividend",
    "cash_dividend": "Cash dividend", "acquisition": "Buying or selling a company",
    "quarterly_report": "Quarterly report", "annual_report": "Annual report",
    "unusual_move": "Reply on unusual price move", "reply_to_news": "Reply to a news report",
    "offering": "New shares offered", "insider": "Insider or big holder change",
    "officers": "Change in directors or officers", "briefing": "Analysts' briefing",
    "results": "Press release", "material": "Material information", "halt": "Trading halt or delisting",
    "meeting": "Stockholders' meeting", "other": "Other",
}


def kind(template: str) -> str:
    t = str(template).lower()
    for k, words in KINDS:
        if any(w in t for w in words):
            return k
    return "other"


def update(today: date | None = None) -> int:
    """Add new filings to data/ph/disclosures.csv, a month at a time. Returns rows added."""
    today = today or date.today()
    old = load_raw()
    start = (old["time"].max().date() - timedelta(days=5)) if len(old) else today - timedelta(days=START_DAYS)
    parts, d = [], start
    while d <= today:
        e = min(today, (pd.Timestamp(d) + pd.offsets.MonthEnd(0)).date())
        try:
            got = pse_disclosures.search(d, e)
            print(f"disclosures {d} to {e}: {len(got)}", flush=True)
            parts.append(got)
        except Exception as ex:  # keep what we have; the next run tries again
            print(f"disclosures {d} to {e}: failed ({ex})", flush=True)
            break
        d = e + timedelta(days=1)
    new = pd.concat([old, *parts], ignore_index=True)
    new = new.dropna(subset=["time"]).drop_duplicates("edge_id").sort_values("time")
    FILE.parent.mkdir(parents=True, exist_ok=True)
    new.to_csv(FILE, index=False)
    added = len(new) - len(old)
    print(f"disclosures: {added} new, {len(new)} in all")
    return added


def load_raw() -> pd.DataFrame:
    if not FILE.exists():
        return pd.DataFrame(columns=pse_disclosures.COLS)
    return pd.read_csv(FILE, parse_dates=["time"])


def load() -> pd.DataFrame:
    """Filings with symbol and kind. Filings after 3:30 pm count from the next trading day."""
    df = load_raw()
    if df.empty:
        return df.assign(symbol=[], kind=[], day=[])
    uni = pd.read_csv(DATA_DIR / "ph" / "universe.csv", usecols=["cmpy_id", "symbol"])
    df = df.merge(uni, on="cmpy_id", how="left")
    df["kind"] = df["template"].map(kind)
    late = df["time"].dt.hour * 60 + df["time"].dt.minute >= 15 * 60 + 30
    df["day"] = df["time"].dt.normalize() + pd.to_timedelta(late.astype(int), unit="D")
    return df.dropna(subset=["symbol"])


def recent(days: int = 30, asof=None) -> dict:
    """{symbol: [{date, kind, label, template}, ...]} for the last `days` days, newest first."""
    df = load()
    if df.empty:
        return {}
    asof = pd.Timestamp(asof) if asof is not None else df["time"].max()
    df = df[(df["time"] > asof - pd.Timedelta(days=days)) & (df["kind"] != "other")]
    out = {}
    for r in df.sort_values("time", ascending=False).itertuples():
        out.setdefault(r.symbol, []).append({
            "date": r.time.strftime("%Y-%m-%d"), "kind": r.kind,
            "label": LABEL[r.kind], "template": r.template})
    return out
