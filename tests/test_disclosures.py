import pandas as pd

from stockguide import disclosures
from stockguide.sources.pse_disclosures import parse

ROW = ('<tr><td><a href="/companyInformation/form.do?cmpy_id=125">Philippine National Bank</a></td>'
       '<td><a href="#viewer" onclick="openPopup(\'ab12cd\');return false;">Declaration of Cash Dividends</a></td>'
       '<td class="alignC">6-1</td><td class="alignC">Nov 05, 2026 04:15 PM</td>'
       '<td class="alignC">C07872-2026</td></tr>')


def test_parse_row():
    df = parse(ROW * 2)
    assert len(df) == 2
    r = df.iloc[0]
    assert r.cmpy_id == 125 and r.template == "Declaration of Cash Dividends"
    assert r.time == pd.Timestamp("2026-11-05 16:15") and r.edge_id == "ab12cd"


def test_kinds():
    assert disclosures.kind("Tender Offer Report") == "tender_offer"
    assert disclosures.kind("Share Buy-Back Transactions") == "buyback"
    assert disclosures.kind("Quarterly Report") == "quarterly_report"
    assert disclosures.kind("Something new") == "other"


def test_load_maps_symbol_and_late_filings(tmp_path, monkeypatch):
    monkeypatch.setattr(disclosures, "DATA_DIR", tmp_path)
    monkeypatch.setattr(disclosures, "FILE", tmp_path / "ph" / "disclosures.csv")
    (tmp_path / "ph").mkdir()
    pd.DataFrame({"cmpy_id": [125], "symbol": ["PNB"]}).to_csv(tmp_path / "ph" / "universe.csv", index=False)
    parse(ROW).to_csv(disclosures.FILE, index=False)
    df = disclosures.load()
    assert df.iloc[0].symbol == "PNB" and df.iloc[0].kind == "cash_dividend"
    assert df.iloc[0].day == pd.Timestamp("2026-11-06")  # filed after the close
    assert disclosures.recent(30)["PNB"][0]["label"] == "Cash dividend"


def test_insider_trades_parse():
    from stockguide.sources.pse_disclosures import insider_trades
    t = ("Price per Share Common Shares Dec 7, 2026 2,930,000 A 0.2400 I Held indirectly "
         "Common Shares Dec 10, 2026 100,000 D 0.2410 I Held")
    tr = insider_trades(t)
    assert list(tr["side"]) == ["A", "D"] and tr["shares"].iloc[0] == 2_930_000


def test_financial_numbers():
    from stockguide.sources.pse_disclosures import financial_numbers
    q = ("For the quarterly period ended Sep 30, 2026 Income Statement Gross Revenue 46,196 40,948 132,400 133,986 "
         "Net Income Attributable toParent Equity Holder (3,943) 3,349 14,729 17,389 Earnings/(Loss) Per Share(Basic) 0.46 0.39 1.72 2")
    f = financial_numbers(q)
    assert f["revenue_cur"] == 46196 and f["net_parent_cur"] == -3943 and f["eps_prev"] == 0.39
    a = ("year ended Dec 31, 2025 Income Statement Gross Revenue 1,016 1,127 "
         "Net Income/(Loss) Attributable to Parent Equity Holder 448 471")
    f = financial_numbers(a)
    assert f["period_end"].year == 2025 and f["net_parent_prev"] == 471
