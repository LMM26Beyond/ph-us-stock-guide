# Back-test: United States

Oct 2017 to Dec 2026, starting with $20,000 and up to 40 stocks.

**Current rules.** Each month-end the stocks are scored with only the data known that day. Holdings scoring below 60 are sold. Free slots are filled with the report's buy candidates (score 70+, above the 200-day average, RSI ≤ 75, at most 30% above the 50-day average, average daily range at most 5% of the price) at the next day's open, in equal amounts.

Costs per trade: no commission, 0.003% regulatory fees and 0.05% slippage each way.

| Strategy | Yearly return | Total | Worst drop | Sharpe | Trades | Wins | Avg trade |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current rules | +17.5% | +334.7% | -43.1% | 0.67 | 507 | 41% | +18.2% |
| Old rules (3 × ATR trailing stop, no buys in a downtrend, sell below 50, no range limit) | -0.1% | -0.9% | -42.0% | 0.11 | 1918 | 34% | +0.2% |
| Current rules, smaller amounts in more volatile stocks | +11.5% | +168.9% | -31.3% | 0.61 | 527 | 42% | +17.4% |
| Current rules, half as many stocks | +16.5% | +300.6% | -47.6% | 0.64 | 241 | 45% | +17.1% |
| Current rules + only profitable companies | +11.3% | +165.0% | -45.0% | 0.52 | 535 | 40% | +9.3% |
| Current rules + only ROE of 15% or more | +12.4% | +188.7% | -39.1% | 0.56 | 549 | 41% | +9.7% |
| Current rules + only P/E of 25 or less | +10.1% | +140.6% | -41.8% | 0.50 | 565 | 44% | +8.1% |
| Hold the index | +12.1% | +183.4% | -33.9% | 0.70 | – | – | – |

"Hold the index" is the S&P 500 with no costs and no dividends; the stock prices also exclude dividends, so the comparison is like for like.

## Tuned period and test period

The rule settings were the best of those tried on data up to Dec 2022, and the same settings came out on top in both markets. The later years were not used to pick them, so they are a fairer test, though not a perfectly blind one.

| Period | Current rules | S&P 500 |
|---|---:|---:|
| To Dec 2022 (tuned) | +14.3% a year | +8.0% a year |
| From Jan 2023 (test) | +23.0% a year | +17.9% a year |

## Position size

The current rules put an equal amount in each of up to 40 stocks. Two alternatives:

| Strategy | Yearly return | Worst drop | Tuned period | Test period |
|---|---:|---:|---:|---:|
| Current rules | +17.5% | -43.1% | +14.3% | +23.0% |
| Current rules, smaller amounts in more volatile stocks | +11.5% | -31.3% | +7.5% | +17.5% |
| Current rules, half as many stocks | +16.5% | -47.6% | +11.2% | +25.0% |

"Smaller amounts in more volatile stocks" scales each stock's amount by 2% divided by its average daily range as a share of the price, from half to double the equal amount. It gives smaller drops for a lower return: a choice for a cautious investor, not a free improvement. Holding fewer stocks made the swings bigger without raising the return in the tuned period, so keep the full number of stocks.

## Fundamentals filters

The same rules, but buying only companies that pass a test on their latest SEC filings as of each month-end (a company without the figure is skipped).

| Strategy | Tuned period | Test period |
|---|---:|---:|
| Current rules | +14.3% a year | +23.0% a year |
| Current rules + only profitable companies | +2.1% a year | +25.5% a year |
| Current rules + only ROE of 15% or more | +4.0% a year | +25.1% a year |
| Current rules + only P/E of 25 or less | +4.1% a year | +19.2% a year |

No filter beat the current rules in both periods. Strong momentum stocks are often young or fast-growing companies with losses or high P/Es, and the filters screen out exactly those. So the report shows P/E, P/B, ROE and growth as context only.

## Year by year

| Year | Current rules | S&P 500 | Difference |
|---|---:|---:|---:|
| 2017 | +3.3% | +3.8% | -0.6% |
| 2018 | -11.7% | -6.2% | -5.4% |
| 2019 | +24.9% | +28.9% | -4.0% |
| 2020 | +66.7% | +16.3% | +50.5% |
| 2021 | +14.4% | +26.9% | -12.5% |
| 2022 | -8.2% | -19.4% | +11.3% |
| 2023 | +12.2% | +24.2% | -12.0% |
| 2024 | +59.9% | +23.3% | +36.6% |
| 2025 | +29.5% | +16.4% | +13.1% |
| 2026 | -6.3% | +6.6% | -12.9% |

## Verdict

Following the current rules returned +17.5% a year against +12.1% for the S&P 500, after costs. The rules beat the index. The worst drop along the way was -43.1%, so expect deep falls and size your money accordingly.

What the tuning found: tight trailing stops (3 × ATR) sold good stocks on normal dips and were the biggest drag; sitting out market downtrends missed the rebounds; and the most erratic stocks (daily range above 5% of the price) hurt more than they helped.

Limits: delisted stocks are missing (which flatters the rules, more so in the US), dividends are ignored on both sides, and a past result does not promise a future one.
