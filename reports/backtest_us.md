# Back-test: United States

Oct 2017 to Dec 2026, starting with $20,000 and up to 40 stocks.

**Current rules.** Each month-end the stocks are scored with only the data known that day. Holdings scoring below 60 are sold. Free slots are filled with the report's buy candidates (score 70+, above the 200-day average, RSI ≤ 75, at most 30% above the 50-day average, average daily range at most 5% of the price) at the next day's open, in equal amounts.

Costs per trade: no commission, 0.003% regulatory fees and 0.05% slippage each way.

| Strategy | Yearly return | Total | Worst drop | Sharpe | Trades | Wins | Avg trade |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current rules | +17.6% | +340.8% | -43.7% | 0.67 | 499 | 42% | +18.6% |
| Old rules (3 × ATR trailing stop, no buys in a downtrend, sell below 50, no range limit) | -0.4% | -3.5% | -41.9% | 0.09 | 1926 | 34% | +0.2% |
| Current rules, smaller amounts in more volatile stocks | +11.4% | +168.0% | -31.5% | 0.61 | 526 | 42% | +17.4% |
| Current rules, half as many stocks | +15.8% | +282.9% | -49.6% | 0.62 | 244 | 44% | +16.4% |
| Current rules + only profitable companies | +11.8% | +177.1% | -44.7% | 0.53 | 533 | 40% | +9.5% |
| Current rules + only ROE of 15% or more | +12.3% | +187.6% | -39.3% | 0.56 | 547 | 40% | +10.3% |
| Current rules + only P/E of 25 or less | +9.3% | +125.5% | -41.4% | 0.47 | 566 | 43% | +7.3% |
| Hold the index | +12.2% | +185.4% | -33.9% | 0.70 | – | – | – |

"Hold the index" is the S&P 500 with no costs and no dividends; the stock prices also exclude dividends, so the comparison is like for like.

## Tuned period and test period

The rule settings were the best of those tried on data up to Dec 2022, and the same settings came out on top in both markets. The later years were not used to pick them, so they are a fairer test, though not a perfectly blind one.

| Period | Current rules | S&P 500 |
|---|---:|---:|
| To Dec 2022 (tuned) | +14.3% a year | +8.0% a year |
| From Jan 2023 (test) | +23.2% a year | +17.9% a year |

## Position size

The current rules put an equal amount in each of up to 40 stocks. Two alternatives:

| Strategy | Yearly return | Worst drop | Tuned period | Test period |
|---|---:|---:|---:|---:|
| Current rules | +17.6% | -43.7% | +14.3% | +23.2% |
| Current rules, smaller amounts in more volatile stocks | +11.4% | -31.5% | +7.5% | +17.3% |
| Current rules, half as many stocks | +15.8% | -49.6% | +10.3% | +24.6% |

"Smaller amounts in more volatile stocks" scales each stock's amount by 2% divided by its average daily range as a share of the price, from half to double the equal amount. It gives smaller drops for a lower return: a choice for a cautious investor, not a free improvement. Holding fewer stocks made the swings bigger without raising the return in the tuned period, so keep the full number of stocks.

## Fundamentals filters

The same rules, but buying only companies that pass a test on their latest SEC filings as of each month-end (a company without the figure is skipped).

| Strategy | Tuned period | Test period |
|---|---:|---:|
| Current rules | +14.3% a year | +23.2% a year |
| Current rules + only profitable companies | +2.2% a year | +26.3% a year |
| Current rules + only ROE of 15% or more | +4.4% a year | +24.1% a year |
| Current rules + only P/E of 25 or less | +3.8% a year | +17.5% a year |

No filter beat the current rules in both periods. Strong momentum stocks are often young or fast-growing companies with losses or high P/Es, and the filters screen out exactly those. So the report shows P/E, P/B, ROE and growth as context only.

## Year by year

| Year | Current rules | S&P 500 | Difference |
|---|---:|---:|---:|
| 2017 | +3.3% | +3.8% | -0.6% |
| 2018 | -11.7% | -6.2% | -5.4% |
| 2019 | +23.5% | +28.9% | -5.4% |
| 2020 | +67.4% | +16.3% | +51.1% |
| 2021 | +14.7% | +26.9% | -12.2% |
| 2022 | -7.7% | -19.4% | +11.7% |
| 2023 | +9.1% | +24.2% | -15.1% |
| 2024 | +56.0% | +23.3% | +32.7% |
| 2025 | +33.7% | +16.4% | +17.3% |
| 2026 | -2.9% | +7.4% | -10.3% |

## Verdict

Following the current rules returned +17.6% a year against +12.2% for the S&P 500, after costs. The rules beat the index. The worst drop along the way was -43.7%, so expect deep falls and size your money accordingly.

What the tuning found: tight trailing stops (3 × ATR) sold good stocks on normal dips and were the biggest drag; sitting out market downtrends missed the rebounds; and the most erratic stocks (daily range above 5% of the price) hurt more than they helped.

Limits: delisted stocks are missing (which flatters the rules, more so in the US), dividends are ignored on both sides, and a past result does not promise a future one.
