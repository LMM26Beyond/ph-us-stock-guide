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


def search(start, end, pause: float = 0.3) -> pd.DataFrame:
    """All disclosures filed between start and end (dates), newest first."""
    fmt = lambda d: pd.Timestamp(d).strftime("%m-%d-%Y")
    out, page = [], 1
    while True:
        r = request("POST", f"{BASE}/announcements/search.ax", data={
            "pageNo": page, "companyId": "", "keyword": "", "tmplNm": "",
            "fromDate": fmt(start), "toDate": fmt(end), "sortType": "",
            "dateSortType": "DESC", "cmpySortType": "ASC",
        }, headers={"Referer": f"{BASE}/announcements/form.do"})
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
