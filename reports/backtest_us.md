# Back-test: United States

Oct 2017 to Dec 2026, starting with $20,000 and up to 40 stocks.

**Current rules.** Each month-end the stocks are scored with only the data known that day. Holdings scoring below 60 are sold. Free slots are filled with the report's buy candidates (score 70+, above the 200-day average, RSI ≤ 75, at most 30% above the 50-day average, average daily range at most 5% of the price) at the next day's open, in equal amounts.

Costs per trade: no commission, 0.003% regulatory fees and 0.05% slippage each way.

| Strategy | Yearly return | Total | Worst drop | Sharpe | Trades | Wins | Avg trade |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current rules | +17.3% | +331.8% | -43.3% | 0.66 | 508 | 42% | +17.7% |
| Old rules (3 × ATR trailing stop, no buys in a downtrend, sell below 50, no range limit) | -0.6% | -5.1% | -42.8% | 0.09 | 1929 | 34% | +0.2% |
| Current rules, smaller amounts in more volatile stocks | +11.1% | +162.0% | -30.8% | 0.61 | 526 | 42% | +16.8% |
| Current rules, half as many stocks | +15.7% | +280.0% | -49.6% | 0.63 | 244 | 44% | +16.7% |
| Current rules + only profitable companies | +11.3% | +166.7% | -44.7% | 0.52 | 532 | 41% | +9.8% |
| Current rules + only ROE of 15% or more | +12.2% | +186.8% | -39.3% | 0.55 | 548 | 40% | +10.1% |
| Current rules + only P/E of 25 or less | +9.4% | +126.8% | -41.4% | 0.48 | 566 | 43% | +7.3% |
| Hold the index | +12.3% | +188.6% | -33.9% | 0.70 | – | – | – |

"Hold the index" is the S&P 500 with no costs and no dividends; the stock prices also exclude dividends, so the comparison is like for like.

## Tuned period and test period

The rule settings were the best of those tried on data up to Dec 2022, and the same settings came out on top in both markets. The later years were not used to pick them, so they are a fairer test, though not a perfectly blind one.

| Period | Current rules | S&P 500 |
|---|---:|---:|
| To Dec 2022 (tuned) | +14.4% a year | +8.0% a year |
| From Jan 2023 (test) | +22.4% a year | +18.2% a year |

## Position size

The current rules put an equal amount in each of up to 40 stocks. Two alternatives:

| Strategy | Yearly return | Worst drop | Tuned period | Test period |
|---|---:|---:|---:|---:|
| Current rules | +17.3% | -43.3% | +14.4% | +22.4% |
| Current rules, smaller amounts in more volatile stocks | +11.1% | -30.8% | +7.8% | +16.1% |
| Current rules, half as many stocks | +15.7% | -49.6% | +10.8% | +23.4% |

"Smaller amounts in more volatile stocks" scales each stock's amount by 2% divided by its average daily range as a share of the price, from half to double the equal amount. It gives smaller drops for a lower return: a choice for a cautious investor, not a free improvement. Holding fewer stocks made the swings bigger without raising the return in the tuned period, so keep the full number of stocks.

## Fundamentals filters

The same rules, but buying only companies that pass a test on their latest SEC filings as of each month-end (a company without the figure is skipped).

| Strategy | Tuned period | Test period |
|---|---:|---:|
| Current rules | +14.4% a year | +22.4% a year |
| Current rules + only profitable companies | +2.2% a year | +25.0% a year |
| Current rules + only ROE of 15% or more | +4.4% a year | +23.9% a year |
| Current rules + only P/E of 25 or less | +3.8% a year | +17.6% a year |

No filter beat the current rules in both periods. Strong momentum stocks are often young or fast-growing companies with losses or high P/Es, and the filters screen out exactly those. So the report shows P/E, P/B, ROE and growth as context only.

## Year by year

| Year | Current rules | S&P 500 | Difference |
|---|---:|---:|---:|
| 2017 | +3.3% | +3.8% | -0.6% |
| 2018 | -11.7% | -6.2% | -5.4% |
| 2019 | +23.8% | +28.9% | -5.1% |
| 2020 | +68.0% | +16.3% | +51.7% |
| 2021 | +16.7% | +26.9% | -10.2% |
| 2022 | -9.4% | -19.4% | +10.0% |
| 2023 | +9.0% | +24.2% | -15.2% |
| 2024 | +54.9% | +23.3% | +31.6% |
| 2025 | +34.0% | +16.4% | +17.6% |
| 2026 | -4.8% | +8.6% | -13.4% |

## Verdict

Following the current rules returned +17.3% a year against +12.3% for the S&P 500, after costs. The rules beat the index. The worst drop along the way was -43.3%, so expect deep falls and size your money accordingly.

What the tuning found: tight trailing stops (3 × ATR) sold good stocks on normal dips and were the biggest drag; sitting out market downtrends missed the rebounds; and the most erratic stocks (daily range above 5% of the price) hurt more than they helped.

Limits: delisted stocks are missing (which flatters the rules, more so in the US), dividends are ignored on both sides, and a past result does not promise a future one.
