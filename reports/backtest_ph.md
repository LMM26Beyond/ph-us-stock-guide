# Back-test: Philippines (PSE)

Sep 2014 to Dec 2026, starting with ₱1,000,000 and up to 10 stocks.

**Current rules.** Each month-end the stocks are scored with only the data known that day. Holdings scoring below 60 are sold. Free slots are filled with the report's buy candidates (score 70+, above the 200-day average, RSI ≤ 75, at most 30% above the 50-day average, average daily range at most 5% of the price) at the next day's open, in equal amounts.

Costs per trade: 0.25% commission (min ₱20) + 12% VAT, 0.015% PSE and SCCP fees, 0.6% sales tax on sells, and 0.2% slippage each way, about 1.3% for a round trip. Shares are bought in whole board lots.

| Strategy | Yearly return | Total | Worst drop | Sharpe | Trades | Wins | Avg trade |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current rules | +6.5% | +117.0% | -45.7% | 0.40 | 223 | 34% | +3.9% |
| Old rules (3 × ATR trailing stop, no buys in a downtrend, sell below 50, no range limit) | -0.7% | -8.0% | -47.4% | 0.03 | 490 | 33% | -0.3% |
| Current rules, smaller amounts in more volatile stocks | +4.8% | +77.1% | -33.9% | 0.37 | 226 | 35% | +3.9% |
| Current rules, half as many stocks | -0.3% | -3.4% | -59.6% | 0.12 | 111 | 34% | +1.1% |
| Current rules + Rule 1 (skip strong-close buys) | +8.2% | +161.0% | -42.9% | 0.47 | 222 | 35% | +4.4% |
| Current rules + shock rule (sell everything) | +3.7% | +56.1% | -26.6% | 0.34 | 371 | 40% | +1.8% |
| Current rules + Rule 1 + shock rule, keep mining/power/food | +6.0% | +104.3% | -26.4% | 0.42 | 298 | 40% | +2.5% |
| Same + buy only above the 50-day average and within 20% of the 1-year high | +6.6% | +118.6% | -25.5% | 0.45 | 288 | 40% | +3.0% |
| Same, with idle cash in a money-market fund at 4% a year | +7.7% | +147.8% | -25.3% | 0.51 | 289 | 40% | +2.7% |
| Hold the index | -1.6% | -17.7% | -47.9% | -0.01 | – | – | – |

"Hold the index" is the PSEi with no costs and no dividends; the stock prices also exclude dividends, so the comparison is like for like.

## Tuned period and test period

The rule settings were the best of those tried on data up to Dec 2022, and the same settings came out on top in both markets. The later years were not used to pick them, so they are a fairer test, though not a perfectly blind one.

| Period | Current rules | PSEi |
|---|---:|---:|
| To Dec 2022 (tuned) | +5.0% a year | -1.8% a year |
| From Jan 2023 (test) | +9.2% a year | -1.0% a year |

## Position size

The current rules put an equal amount in each of up to 10 stocks. Two alternatives:

| Strategy | Yearly return | Worst drop | Tuned period | Test period |
|---|---:|---:|---:|---:|
| Current rules | +6.5% | -45.7% | +5.0% | +9.2% |
| Current rules, smaller amounts in more volatile stocks | +4.8% | -33.9% | +3.1% | +8.2% |
| Current rules, half as many stocks | -0.3% | -59.6% | -5.8% | +12.1% |

"Smaller amounts in more volatile stocks" scales each stock's amount by 2% divided by its average daily range as a share of the price, from half to double the equal amount. It gives smaller drops for a lower return: a choice for a cautious investor, not a free improvement. Holding fewer stocks made the swings bigger without raising the return in the tuned period, so keep the full number of stocks.

## Outside shocks and candle Rule 1

The shock rule sells everything when oil, the peso, the US fear index (VIX) or US rates jump while the PSEi is below its 50-day average, and buys the latest list again after two calm weeks with the PSEi back above it. Rule 1 skips buying a stock on a day it closed at its high on a wide range. News headlines are not part of the test: they have no usable history.

| Strategy | Yearly return | Worst drop | Tuned period | Test period |
|---|---:|---:|---:|---:|
| Current rules | +6.5% | -45.7% | +5.0% | +9.2% |
| Current rules + Rule 1 (skip strong-close buys) | +8.2% | -42.9% | +5.8% | +13.2% |
| Current rules + shock rule (sell everything) | +3.7% | -26.6% | +5.2% | +0.3% |
| Current rules + Rule 1 + shock rule, keep mining/power/food | +6.0% | -26.4% | +5.6% | +6.2% |
| Same + buy only above the 50-day average and within 20% of the 1-year high | +6.6% | -25.5% | +6.2% | +6.8% |
| Same, with idle cash in a money-market fund at 4% a year | +7.7% | -25.3% | +7.4% | +7.7% |
| Hold the index | -1.6% | -47.9% | -1.8% | -1.0% |

Selling everything on a shock cuts the worst drop but misses rebounds, so it earns less; keeping mining, power and food stocks (which fell least in past shocks) recovers most of the gap. The app follows that last one (SHOCK_MODE in stockguide/config.py).

## Year by year

| Year | Current rules | PSEi | Difference |
|---|---:|---:|---:|
| 2014 | +4.3% | -0.6% | +4.9% |
| 2015 | -7.5% | -3.0% | -4.5% |
| 2016 | +12.0% | -0.4% | +12.4% |
| 2017 | +57.7% | +15.5% | +42.2% |
| 2018 | -22.3% | -14.6% | -7.7% |
| 2019 | -1.9% | +5.3% | -7.2% |
| 2020 | +17.8% | -8.0% | +25.8% |
| 2021 | +28.2% | +0.3% | +27.9% |
| 2022 | -23.5% | -6.7% | -16.8% |
| 2023 | -4.0% | +1.7% | -5.7% |
| 2024 | +41.8% | +2.8% | +39.0% |
| 2025 | +19.6% | -4.4% | +24.0% |
| 2026 | -11.2% | -4.1% | -7.1% |

## Verdict

Following the current rules returned +6.5% a year against -1.6% for the PSEi, after costs. The rules beat the index. The worst drop along the way was -45.7%, so expect deep falls and size your money accordingly.

What the tuning found: tight trailing stops (3 × ATR) sold good stocks on normal dips and were the biggest drag; sitting out market downtrends missed the rebounds; and the most erratic stocks (daily range above 5% of the price) hurt more than they helped.

Limits: delisted stocks are missing (which flatters the rules, more so in the US), dividends are ignored on both sides, and a past result does not promise a future one.
