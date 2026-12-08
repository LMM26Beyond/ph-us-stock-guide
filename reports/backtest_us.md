# Back-test: United States

Oct 2017 to Dec 2026, starting with $20,000 and up to 40 stocks.

**Current rules.** Each month-end the stocks are scored with only the data known that day. Holdings scoring below 60 are sold. Free slots are filled with the report's buy candidates (score 70+, above the 200-day average, RSI ≤ 75, at most 30% above the 50-day average, average daily range at most 5% of the price) at the next day's open, in equal amounts.

Costs per trade: no commission, 0.003% regulatory fees and 0.05% slippage each way.

| Strategy | Yearly return | Total | Worst drop | Sharpe | Trades | Wins | Avg trade |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current rules | +17.4% | +330.1% | -43.1% | 0.67 | 505 | 41% | +17.0% |
| Old rules (3 × ATR trailing stop, no buys in a downtrend, sell below 50, no range limit) | -0.4% | -3.4% | -41.9% | 0.09 | 1915 | 35% | +0.2% |
| Current rules, smaller amounts in more volatile stocks | +10.9% | +156.5% | -31.3% | 0.60 | 529 | 41% | +16.5% |
| Current rules, half as many stocks | +16.3% | +294.9% | -47.6% | 0.64 | 244 | 44% | +16.3% |
| Current rules + only profitable companies | +11.1% | +160.7% | -45.0% | 0.51 | 535 | 40% | +9.3% |
| Current rules + only ROE of 15% or more | +12.4% | +189.5% | -39.4% | 0.56 | 548 | 40% | +9.7% |
| Current rules + only P/E of 25 or less | +10.6% | +150.1% | -41.7% | 0.52 | 563 | 44% | +8.1% |
| Hold the index | +12.0% | +180.5% | -33.9% | 0.69 | – | – | – |

"Hold the index" is the S&P 500 with no costs and no dividends; the stock prices also exclude dividends, so the comparison is like for like.

## Tuned period and test period

The rule settings were the best of those tried on data up to Dec 2022, and the same settings came out on top in both markets. The later years were not used to pick them, so they are a fairer test, though not a perfectly blind one.

| Period | Current rules | S&P 500 |
|---|---:|---:|
| To Dec 2022 (tuned) | +13.7% a year | +8.0% a year |
| From Jan 2023 (test) | +23.6% a year | +17.6% a year |

## Position size

The current rules put an equal amount in each of up to 40 stocks. Two alternatives:

| Strategy | Yearly return | Worst drop | Tuned period | Test period |
|---|---:|---:|---:|---:|
| Current rules | +17.4% | -43.1% | +13.7% | +23.6% |
| Current rules, smaller amounts in more volatile stocks | +10.9% | -31.3% | +7.5% | +16.1% |
| Current rules, half as many stocks | +16.3% | -47.6% | +10.7% | +25.1% |

"Smaller amounts in more volatile stocks" scales each stock's amount by 2% divided by its average daily range as a share of the price, from half to double the equal amount. It gives smaller drops for a lower return: a choice for a cautious investor, not a free improvement. Holding fewer stocks made the swings bigger without raising the return in the tuned period, so keep the full number of stocks.

## Fundamentals filters

The same rules, but buying only companies that pass a test on their latest SEC filings as of each month-end (a company without the figure is skipped).

| Strategy | Tuned period | Test period |
|---|---:|---:|
| Current rules | +13.7% a year | +23.6% a year |
| Current rules + only profitable companies | +2.1% a year | +24.9% a year |
| Current rules + only ROE of 15% or more | +4.0% a year | +25.1% a year |
| Current rules + only P/E of 25 or less | +4.2% a year | +20.2% a year |

No filter beat the current rules in both periods. Strong momentum stocks are often young or fast-growing companies with losses or high P/Es, and the filters screen out exactly those. So the report shows P/E, P/B, ROE and growth as context only.

## Year by year

| Year | Current rules | S&P 500 | Difference |
|---|---:|---:|---:|
| 2017 | +3.3% | +3.8% | -0.6% |
| 2018 | -11.7% | -6.2% | -5.4% |
| 2019 | +24.9% | +28.9% | -4.0% |
| 2020 | +66.7% | +16.3% | +50.5% |
| 2021 | +10.8% | +26.9% | -16.1% |
| 2022 | -7.9% | -19.4% | +11.5% |
| 2023 | +11.4% | +24.2% | -12.9% |
| 2024 | +47.7% | +23.3% | +24.4% |
| 2025 | +29.5% | +16.4% | +13.1% |
| 2026 | +4.2% | +5.5% | -1.3% |

## Verdict

Following the current rules returned +17.4% a year against +12.0% for the S&P 500, after costs. The rules beat the index. The worst drop along the way was -43.1%, so expect deep falls and size your money accordingly.

What the tuning found: tight trailing stops (3 × ATR) sold good stocks on normal dips and were the biggest drag; sitting out market downtrends missed the rebounds; and the most erratic stocks (daily range above 5% of the price) hurt more than they helped.

Limits: delisted stocks are missing (which flatters the rules, more so in the US), dividends are ignored on both sides, and a past result does not promise a future one.
