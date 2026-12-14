"""Company disclosures from PSE Edge (edge.pse.com.ph/announcements).

Every filing a listed company makes: dividends, quarterly and annual reports,
tender offers, buy-backs, acquisitions, replies to unusual price movement and so on.
PSE Edge only keeps about the last two years in this listing.
"""
import html
import re
import time

import pandas as pd

from .http import request

BASE = "https://edge.pse.com.ph"
ROW = re.compile(
    r"cmpy_id=(\d+)[^>]*>([^<]*)</a>\s*</td>\s*<td[^>]*>\s*"
    r"<a[^>]*openPopup\('([^']+)'\)[^>]*>([^<]*)</a>\s*</td>\s*"
    r"<td[^>]*>([^<]*)</td>\s*<td[^>]*>([^<]*)</td>\s*<td[^>]*>([^<]*)</td>",
    re.S,
)
COLS = ["time", "cmpy_id", "company", "template", "form", "circular", "edge_id"]


def parse(text: str) -> pd.DataFrame:
    rows = []
    for cmpy, name, eid, tmpl, form, when, circ in ROW.findall(text):
        clean = lambda s: html.unescape(s).strip()
        rows.append({"time": clean(when), "cmpy_id": int(cmpy), "company": clean(name),
                     "template": clean(tmpl), "form": clean(form),
                     "circular": clean(circ), "edge_id": eid})
    df = pd.DataFrame(rows, columns=COLS)
    df["time"] = pd.to_datetime(df["time"], format="%b %d, %Y %I:%M %p", errors="coerce")
    return df


def search(start, end, pause: float = 0.3, section: str = "announcements") -> pd.DataFrame:
    """All disclosures filed between start and end (dates), newest first.
    section "financialReports" lists the quarterly and annual reports instead."""
    fmt = lambda d: pd.Timestamp(d).strftime("%m-%d-%Y")
    out, page = [], 1
    while True:
        r = request("POST", f"{BASE}/{section}/search.ax", data={
            "pageNo": page, "companyId": "", "keyword": "", "tmplNm": "",
            "fromDate": fmt(start), "toDate": fmt(end), "sortType": "",
            "dateSortType": "DESC", "cmpySortType": "ASC",
        }, headers={"Referer": f"{BASE}/{section}/form.do"})
        df = parse(r.text)
        if df.empty and "openPopup" in r.text:  # page layout changed: show a sample
            i = r.text.index("openPopup")
            print("could not read rows near:", r.text[max(0, i - 400):i + 400], flush=True)
        out.append(df)
        pages = [int(p) for p in re.findall(r"goPage\((\d+)\)", r.text)]
        if df.empty or page >= max(pages, default=page):
            break
        page += 1
        time.sleep(pause)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame(columns=COLS)


TRADE = re.compile(r"([A-Z][a-z]{2} \d{1,2}, \d{4})\s+([\d,]+)\s+(A|D)\s+([\d,]*\.?\d+)")


def document_text(edge_id: str) -> str:
    """Plain text of one filing (the form shown in the PSE Edge viewer)."""
    viewer = request("GET", f"{BASE}/openDiscViewer.do", params={"edge_no": edge_id}).text
    m = re.search(r"downloadHtml\.do\?file_id=(\d+)", viewer)
    if not m:
        return ""
    body = request("GET", f"{BASE}/downloadHtml.do", params={"file_id": m.group(1)}).text
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.sub(r"\s+", " ", text)


def insider_trades(text: str) -> pd.DataFrame:
    """Rows of a 'Change in Shareholdings of Directors and Principal Officers' form:
    date, shares, side (A = acquired, D = disposed), price."""
    rows = [{"date": pd.to_datetime(d, format="%b %d, %Y", errors="coerce"),
             "shares": float(n.replace(",", "")), "side": side,
             "price": float(p.replace(",", ""))}
            for d, n, side, p in TRADE.findall(text)]
    return pd.DataFrame(rows, columns=["date", "shares", "side", "price"])


NUM = r"(\(?-?[\d,]+(?:\.\d+)?\)?)"
FIN_LINES = {
    "revenue": r"Gross Revenue",
    "net_income": r"Net Income/\(Loss\) After Tax",
    "net_parent": r"Net Income(?:/\(Loss\))? Attributable to\s*Parent Equity Holder",
    "eps": r"Earnings/\(Loss\) Per Share\s*\(Basic\)",
}


def _num(s: str) -> float:
    neg = s.startswith("(") or s.startswith("-")
    v = float(s.strip("()-").replace(",", ""))
    return -v if neg else v


def financial_numbers(text: str) -> dict:
    """Headline figures of a quarterly (17-Q) or annual (17-A) report:
    this period and the same period a year before, e.g. revenue_cur / revenue_prev."""
    out = {}
    m = re.search(r"(?:period|year) ended\s+([A-Z][a-z]{2} \d{1,2}, \d{4})", text)
    out["period_end"] = pd.to_datetime(m.group(1), format="%b %d, %Y", errors="coerce") if m else pd.NaT
    for key, label in FIN_LINES.items():
        m = re.search(label + r"\s+" + NUM + r"\s+" + NUM, text)
        if m:
            out[f"{key}_cur"], out[f"{key}_prev"] = _num(m.group(1)), _num(m.group(2))
    return out
