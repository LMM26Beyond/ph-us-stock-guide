"""A/B check for rule changes: back-test two versions of the code on the same data.

  python scripts/abtest.py dump OUT.json      (run from a checkout: backtests its stockguide/)
  python scripts/abtest.py compare BASE.json HEAD.json   (prints a Markdown report)

The Rules check workflow runs this on every pull request that touches stockguide/:
once on the main branch's code, once on the pull request's, with the same price data.
A change that isn't meant to alter the rules should give identical trades.
"""
import hashlib
import json
import sys
from pathlib import Path


def dump(out: str) -> None:
    sys.path.insert(0, str(Path.cwd()))
    from stockguide import backtest
    from stockguide.config import MARKETS
    res = {}
    for m in MARKETS:
        eq, tr = backtest.run(m)["results"]["Current rules"]
        s = backtest.stats(eq, tr)
        keys = [] if tr is None or tr.empty else \
            [f"{r.symbol}|{r.bought:%Y-%m-%d}|{r.sold:%Y-%m-%d}|{r.why}" for r in tr.itertuples()]
        res[m] = {"stats": {k: float(v) for k, v in s.items()}, "trades": len(keys),
                  "hash": hashlib.sha256("\n".join(keys).encode()).hexdigest()[:12],
                  "keys": keys, "from": f"{eq.index[0]:%Y-%m-%d}", "to": f"{eq.index[-1]:%Y-%m-%d}"}
        print(f"{m}: {s.get('cagr', float('nan')):+.2%} a year, {len(keys)} trades")
    Path(out).write_text(json.dumps(res))


def compare(base_file: str, head_file: str) -> str:
    base, head = json.loads(Path(base_file).read_text()), json.loads(Path(head_file).read_text())
    pct = lambda x: "–" if x is None else f"{100 * x:+.1f}%"
    rows = [("A year (after costs)", "cagr", pct), ("Worst drop", "max_dd", pct),
            ("Sharpe", "sharpe", lambda x: "–" if x is None else f"{x:.2f}"),
            ("Winning trades", "win_rate", lambda x: "–" if x is None else f"{100 * x:.0f}%"),
            ("Trades", "trades", lambda x: "–" if x is None else f"{x:.0f}")]
    L = ["<!-- ab-check -->", "## Rules check: this pull request vs main", "",
         "Both versions back-tested on the same price data, current rules only.", ""]
    for m, label in (("ph", "PSE"), ("us", "US")):
        b, h = base.get(m), head.get(m)
        if not b or not h:
            L += [f"**{label}:** not run.", ""]
            continue
        same = b["hash"] == h["hash"]
        L += [f"### {label} ({h['from'][:4]} to {h['to'][:7]})", "",
              "| | main | this PR | change |", "|---|---:|---:|---:|"]
        for name, k, f in rows:
            x, y = b["stats"].get(k), h["stats"].get(k)
            d = "" if x is None or y is None else ("same" if abs(y - x) < 1e-9 else
                                                    (f"{100 * (y - x):+.1f} pts" if k in ("cagr", "max_dd", "win_rate") else f"{y - x:+.2f}"))
            L.append(f"| {name} | {f(x)} | {f(y)} | {d} |")
        if same:
            L += ["", "✅ **Identical trades.** This change doesn't alter what the rules buy or sell.", ""]
        else:
            bk, hk = set(b["keys"]), set(h["keys"])
            gone, new = sorted(bk - hk), sorted(hk - bk)
            L += ["", f"⚠️ **Trades differ:** {len(gone)} only on main, {len(new)} only in this PR. "
                      "Check that this is intended.", ""]
            ex = [f"- only on main: `{k}`" for k in gone[:5]] + [f"- only in this PR: `{k}`" for k in new[:5]]
            if ex:
                L += ["<details><summary>Examples</summary>", "", *ex, "", "</details>", ""]
    L.append("A past result does not promise a future one; a better back-test can also mean over-fitting.")
    return "\n".join(L)


if __name__ == "__main__":
    if sys.argv[1] == "dump":
        dump(sys.argv[2])
    elif sys.argv[1] == "compare":
        print(compare(sys.argv[2], sys.argv[3]))
