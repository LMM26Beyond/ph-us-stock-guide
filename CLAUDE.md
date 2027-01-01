# PH & US stock guide — notes for Claude

Daily candles for every PSE and US stock, a study of which candlestick patterns and indicators actually
worked, and reports that rank stocks to buy or avoid and say whether to hold or sell. Published as a
GitHub Pages dashboard (installable on a phone) and as daily alert comments on the "Stock alerts" issue.

The owner is not a programmer and often gives directions from their phone. Explain results in plain,
short language, lead with anything you need from them, and keep work pushed to GitHub (a branch + PR,
or `main` when asked) so it is reachable from the phone.

## Rules that always apply

- **This repository is public.** Never commit `portfolio.csv`, `reports/portfolio.md`, API keys, tokens
  or anything personal. Check `git status` before every commit.
- **Not financial advice.** Keep the disclaimer in the README and reports. Signals are probabilities;
  never word output as a guarantee or as personal advice to buy.
- **Honest testing.** Back-tests use real costs and compare against the index. Test on data the rules
  were not built on (the outlook is tested on 2023 onward). Don't tune rules on the test period, and
  report when a change makes results worse. Delisted stocks are missing (survivorship bias): say so.
- **Data is not in git.** Candles live in `data.tar.gz` (and `fundamentals.tar.gz`) on the `data`
  release. Never commit raw candle data; never delete or overwrite that release without asking.
- **Be polite to sources.** PSE Edge, Yahoo Finance and SEC are free sources: keep request rates low,
  reuse `stockguide/sources/http.py`, and never bypass a block.
- Dates and schedules are in Manila time for the owner (the workflow runs 22:30 UTC = 6:30 am Manila).

## Layout

- `stockguide/__main__.py` — CLI: `update`, `analyze`, `backtest`, `portfolio`, `dashboard`, `all`.
- `stockguide/sources/` — data sources: `pse.py` (PSE Edge), `us_universe.py` + `yahoo.py` (US),
  `sec.py` and `pse_fundamentals.py` (financials), `http.py` (shared requests).
- `fetch.py`, `storage.py` — downloading and storing candles. `indicators.py`, `patterns.py` — signals.
- `study.py`, `score.py`, `backtest.py`, `outlook.py`, `analysis.py`, `report.py` — the study, the buy/avoid
  scoring, the back-test, the candle outlook and the Markdown reports in `reports/`.
- `alerts.py` — posts changes to the "Stock alerts" issue. `dashboard.py` + `stockguide/web/` — the Pages app.
- `.github/workflows/update.yml` — weekday daily update; `fundamentals.yml` — weekly financials.
- `tests/` — pytest suite.

## Commands

```bash
pip install -r requirements.txt
python -m pytest                       # run before every push
python -m stockguide update --market ph --max-minutes 5
python -m stockguide analyze
python -m stockguide dashboard && python -m http.server -d site   # http://localhost:8000
gh release download data --pattern data.tar.gz && tar -xzf data.tar.gz   # get stored candles
```

The first full `update` is long (US takes hours); use `--market` and `--max-minutes` in cloud sessions.

## Helpers

`.claude/agents/` has a **code-reviewer** and a **tester**. Use them after a change and before telling
the owner it is done.
