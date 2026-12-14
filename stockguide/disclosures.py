"""PSE company disclosures: download, sort into kinds, and look up recent filings.

PSE Edge keeps about two years of filings, so the daily update adds the new
ones to data/ph/disclosures.csv and the file grows from there.
"""
import time
from datetime import date, timedelta

import pandas as pd

from .config import DATA_DIR
from .sources import pse_disclosures

FILE = DATA_DIR / "ph" / "disclosures.csv"
INSIDER_FILE = DATA_DIR / "ph" / "insider.csv"
INSIDER_COLS = ["edge_id", "bought", "sold", "trades"]
REPORTS_FILE = DATA_DIR / "ph" / "fin_reports.csv"   # quarterly and annual reports with headline figures
FIN_COLS = ["period_end", "revenue_cur", "revenue_prev", "net_income_cur", "net_income_prev",
            "net_parent_cur", "net_parent_prev", "eps_cur", "eps_prev"]
START_DAYS = 760

# kind -> words in the PSE Edge template name (lower case); first match wins
KINDS = [
    ("tender_offer", ("tender offer",)),
    ("treasury_sale", ("sale of treasury",)),
    ("buyback", ("buy-back", "buyback", "buy back")),
    ("stock_dividend", ("stock dividend", "property dividend")),
    ("cash_dividend", ("cash dividend",)),
    ("acquisition", ("acquisition or disposition", "acquisition", "merger", "consolidation")),
    ("quarterly_report", ("17-q", "quarterly report")),
    ("annual_report", ("17-a", "annual report")),
    ("unusual_move", ("unusual price", "unusual trading")),
    ("reply_to_news", ("clarification of news", "reply to exchange", "reply to inquiry", "news report")),
    ("offering", ("rights offer", "follow-on", "private placement", "issuance of shares", "offering")),
    ("insider", ("beneficial ownership", "23-b", "shareholdings of directors")),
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
    "unusual_move": "Reply on unusual price move", "treasury_sale": "Sale of treasury shares", "reply_to_news": "Reply to a news report",
    "offering": "New shares offered", "insider": "Directors or officers bought or sold shares",
    "insider_buy": "Insiders bought shares", "insider_sell": "Insiders sold shares",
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
    update_insider(new)
    update_reports(today)
    return added


def update_reports(today: date | None = None, max_minutes: float = 60, pause: float = 0.2) -> int:
    """Quarterly (17-Q) and annual (17-A) reports with this period's and last year's
    revenue and profit, into data/ph/fin_reports.csv."""
    today = today or date.today()
    old = pd.read_csv(REPORTS_FILE, parse_dates=["time", "period_end"]) if REPORTS_FILE.exists() \
        else pd.DataFrame(columns=pse_disclosures.COLS + FIN_COLS)
    start = (old["time"].max().date() - timedelta(days=5)) if len(old) else today - timedelta(days=START_DAYS)
    parts, d = [], start
    while d <= today:
        e = min(today, (pd.Timestamp(d) + pd.offsets.MonthEnd(0)).date())
        try:
            parts.append(pse_disclosures.search(d, e, section="financialReports"))
        except Exception as ex:
            print(f"reports {d} to {e}: failed ({ex})", flush=True)
            break
        d = e + timedelta(days=1)
    listed = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=pse_disclosures.COLS)
    listed = listed[~listed["template"].str.startswith("[Amend")]
    todo = listed[~listed["edge_id"].isin(old["edge_id"])].drop_duplicates("edge_id")
    print(f"reports: {len(todo)} new to read", flush=True)
    rows, t0 = [], time.time()
    for r in todo.sort_values("time", ascending=False).to_dict("records"):
        if time.time() - t0 > max_minutes * 60:
            print("reports: time is up; the next run carries on", flush=True)
            break
        try:
            r.update(pse_disclosures.financial_numbers(pse_disclosures.document_text(r["edge_id"])))
        except Exception as ex:
            print(f"report {r['edge_id']}: failed ({ex})", flush=True)
            continue
        rows.append(r)
        time.sleep(pause)
    out = pd.concat([old, pd.DataFrame(rows)], ignore_index=True).drop_duplicates("edge_id").sort_values("time")
    out.to_csv(REPORTS_FILE, index=False)
    print(f"reports: {len(rows)} read, {len(out)} in all", flush=True)
    return len(rows)


def load_reports() -> pd.DataFrame:
    """Reports with symbol, trading day counted from, and profit and revenue growth vs a year before."""
    if not REPORTS_FILE.exists():
        return pd.DataFrame()
    df = pd.read_csv(REPORTS_FILE, parse_dates=["time", "period_end"])
    uni = pd.read_csv(DATA_DIR / "ph" / "universe.csv", usecols=["cmpy_id", "symbol"])
    df = df.merge(uni, on="cmpy_id", how="left").dropna(subset=["symbol"])
    late = df["time"].dt.hour * 60 + df["time"].dt.minute >= 15 * 60 + 30
    df["day"] = df["time"].dt.normalize() + pd.to_timedelta(late.astype(int), unit="D")
    def growth(cur, prev):
        g = (df[cur] - df[prev]) / df[prev].abs()
        return g.where(df[prev].abs() > 0)
    df["profit_growth"] = growth("net_parent_cur", "net_parent_prev").fillna(growth("net_income_cur", "net_income_prev"))
    df["revenue_growth"] = growth("revenue_cur", "revenue_prev")
    return df


def is_insider_form(template) -> bool:
    return str(template).startswith("Change in Shareholdings of Directors")


def update_insider(filings: pd.DataFrame, max_minutes: float = 45, pause: float = 0.2) -> int:
    """Read the directors' and officers' share trades (pesos bought and sold) from
    each new 'Change in Shareholdings' filing into data/ph/insider.csv."""
    done = pd.read_csv(INSIDER_FILE) if INSIDER_FILE.exists() else pd.DataFrame(columns=INSIDER_COLS)
    todo = filings[filings["template"].map(is_insider_form) & ~filings["edge_id"].isin(done["edge_id"])]
    rows, t0 = [], time.time()
    for eid in todo.sort_values("time", ascending=False)["edge_id"]:
        if time.time() - t0 > max_minutes * 60:
            print("insider trades: time is up; the next run carries on", flush=True)
            break
        try:
            tr = pse_disclosures.insider_trades(pse_disclosures.document_text(eid))
        except Exception as ex:
            print(f"insider trades {eid}: failed ({ex})", flush=True)
            continue
        val = tr["shares"] * tr["price"]
        rows.append({"edge_id": eid, "bought": val[tr["side"] == "A"].sum(),
                     "sold": val[tr["side"] == "D"].sum(), "trades": len(tr)})
        time.sleep(pause)
    out = pd.concat([done, pd.DataFrame(rows, columns=INSIDER_COLS)], ignore_index=True)
    out.to_csv(INSIDER_FILE, index=False)
    print(f"insider trades: {len(rows)} filings read, {len(out)} in all", flush=True)
    return len(rows)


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
    df = df[~df["template"].str.startswith("[Amend")]  # corrections of earlier filings
    df = df.merge(uni, on="cmpy_id", how="left")
    df["kind"] = df["template"].map(kind)
    if INSIDER_FILE.exists():
        df = df.merge(pd.read_csv(INSIDER_FILE), on="edge_id", how="left")
        net = df["bought"].fillna(0) - df["sold"].fillna(0)
        df.loc[(df["kind"] == "insider") & (net > 0), "kind"] = "insider_buy"
        df.loc[(df["kind"] == "insider") & (net < 0), "kind"] = "insider_sell"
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
        item = {"date": r.time.strftime("%Y-%m-%d"), "kind": r.kind,
                "label": LABEL[r.kind], "template": r.template, "id": r.edge_id}
        if r.kind.startswith("insider"):
            for k in ("bought", "sold"):
                v = getattr(r, k, None)
                item[k] = round(float(v)) if pd.notna(v) else None
        out.setdefault(r.symbol, []).append(item)
    return out


def latest_reports() -> dict:
    """{symbol: {date, kind, period_end, profit_growth, revenue_growth}} from each stock's newest report."""
    df = load_reports()
    if df.empty:
        return {}
    df = df.sort_values("time").groupby("symbol").tail(1)
    f = lambda x: None if pd.isna(x) else round(float(x), 3)
    return {r.symbol: {"date": r.time.strftime("%Y-%m-%d"),
                       "kind": "annual" if str(r.template).startswith("Annual") else "quarterly",
                       "period_end": None if pd.isna(r.period_end) else r.period_end.strftime("%Y-%m-%d"),
                       "profit_growth": f(r.profit_growth), "revenue_growth": f(r.revenue_growth), "id": r.edge_id}
            for r in df.itertuples()}
