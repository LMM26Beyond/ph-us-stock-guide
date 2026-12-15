# Philippines (PSE) — market guide

Data up to **Tue 15 Dec 2026**. Generated 15 Dec 2026.

> This is an automated technical analysis of past prices, not licensed financial advice. Signals are probabilities, not certainties. Check the company news and fundamentals and size every position so a stop-out is affordable.

## The market: Downtrend

Most stocks fall with the market in a downtrend. Expect bigger swings and consider buying smaller amounts.

| | |
|---|---|
| PSEi | 5,604.59 |
| vs 50-day average | -0.7% |
| vs 200-day average | -5.1% |
| 1 month / 3 months / 12 months | -2.7% / -6.9% / -3.2% |
| RSI (14) | 50 |
| Candles (last 3 days) | none |
| Stocks above their 200-day average | 26% |

PSEi before the first recorded real value is rebuilt from the AETF PSEi-tracker ETF, scaled to index points.

## Buy candidates

Liquid stocks with a score of 70 or more, above their 200-day average, not overextended (RSI ≤ 75, at most 30% above the 50-day average) and not too erratic (average daily range at most 5% of the price), above the 50-day average and within 20% of the 1-year high. Hold while the score stays at 60 or more; sell when it drops below at a month-end. These are the rules tested in [the back-test](backtest_ph.md).

**The market is in a downtrend.** In the back-test, buying anyway did better than waiting (waiting missed the rebounds), but expect bigger swings: consider smaller amounts.

### Outside shocks

**Shock rule ON since 2026-08-20.** Sell everything except mining, power and food stocks, and park the cash in a money-market fund or T-bills while you wait. The gauges have been calm for 13 trading days; the rule clears after 10 calm days with the PSEi back above its 50-day average.

Setting: sell everything except mining, power and food stocks; the list below shows only those.

Stocks that closed at the day's high on a wide range (candle Rule 1) are left off the list today: they fell within 10 days about 60% of the time.

None today.

**How much to buy.** Split the money you set aside for PSE stocks into 10 equal parts and put one part in each pick, working down the list as you have free parts: with ₱100,000 that is ₱10,000 a stock. Holding fewer stocks made the swings bigger without raising the return in [the back-test](backtest_ph.md). *Min. buy* is the cost of one PSE board lot, the smallest amount you can buy. Run the portfolio command with your cash in portfolio.csv to get share counts.

P/E, P/B, ROE (return on equity), profit growth and dividend yield come from the companies' latest reports (PSE Edge; dividend yield is cash dividends with an ex-date in the last 12 months divided by the price). They are shown for context and are not part of the score yet. A loss or a very high P/E is worth a closer look before buying.

## Avoid

Liquid stocks with the weakest scores: falling trend and lagging the market. If you own one, check it in the portfolio section.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| KEEPR | The Keepers Holdings, Inc. | ₱1.50 | ₱1,500 | 13 | -19% | -35% | 29 | – | – | – | – | 7.9% | hammer |
| SMPH | SM Prime Holdings, Inc. | ₱16.00 | ₱1,600 | 19 | -10% | -30% | 40 | 9.7 | 0.9 | +10% | -5% | 2.6% |  |
| PLUS | DigiPlus Interactive Corp. | ₱5.24 | ₱524 | 21 | -40% | -79% | 45 | 2.1 | 0.5 | +24% | -12% | 16.3% |  |
| AREIT | AREIT, Inc. | ₱33.00 | ₱3,300 | 21 | -11% | -22% | 35 | – | 0.9 | – | +31% | 7.8% |  |
| SCC | Semirara Mining and Power Corpor | ₱9.20 | ₱920 | 21 | -47% | -68% | 41 | 2.8 | 0.6 | +21% | +11% | 0.0% | inverted hammer, bearish engulfing |
| RLC | Robinsons Land Corporation | ₱15.36 | ₱1,536 | 22 | -10% | -4% | 43 | 5.3 | 0.4 | +8% | +4% | 6.5% | bullish marubozu |
| MGENR | MGEN Renewables Inc. | ₱1.18 | ₱1,180 | 23 | +1% | -2% | 39 | loss | 0.7 | -4% | +136% | 0.0% | hammer |
| DMC | DMCI Holdings, Inc. | ₱6.34 | ₱634 | 24 | -22% | -40% | 48 | 4.6 | 0.6 | +14% | +27% | 4.9% | bearish engulfing |
| SECB | Security Bank Corporation | ₱60.15 | ₱602 | 24 | -5% | -13% | 43 | 3.9 | 0.3 | +8% | +1% | 5.0% |  |
| GLO | Globe Telecom, Inc. | ₱1,225.00 | ₱6,125 | 24 | -23% | -24% | 30 | 8.0 | 1.1 | +13% | -7% | 8.2% | inverted hammer, hammer |
| CNVRG | Converge Information and Communi | ₱8.02 | ₱802 | 25 | -12% | -49% | 40 | 5.3 | 0.9 | +16% | -9% | 6.1% |  |

## Signals that have worked here

From the history study ([full table](signals_ph.md)). Only these count in the score.

- **breakout 52w high** (up): +0.84% vs the index over 10 days, right way 48% of 3,586 times — works as expected
- **bullish marubozu** (up): -0.21% vs the index over 10 days, right way 43% of 8,029 times — works in reverse
- **bullish engulfing** (up): -0.27% vs the index over 10 days, right way 44% of 5,383 times — works in reverse
- **macd cross up** (up): -0.28% vs the index over 10 days, right way 44% of 8,729 times — works in reverse
- **piercing line** (up): -0.34% vs the index over 10 days, right way 47% of 530 times — works in reverse
- **hammer** (up): -0.62% vs the index over 10 days, right way 44% of 4,815 times — works in reverse
- **dragonfly doji** (up): -0.67% vs the index over 10 days, right way 42% of 2,556 times — works in reverse
- **morning star** (up): -1.25% vs the index over 10 days, right way 36% of 459 times — works in reverse
- **three white soldiers** (up): -1.66% vs the index over 10 days, right way 30% of 77 times — works in reverse
- **gravestone doji** (down): +0.68% vs the index over 10 days, right way 52% of 1,417 times — works in reverse
- **bearish marubozu** (down): +0.33% vs the index over 10 days, right way 49% of 10,008 times — works in reverse
- **hanging man** (down): -0.25% vs the index over 10 days, right way 56% of 6,030 times — works as expected

## Has the score worked?

Each past month-end (155 months), liquid stocks were split into five equal groups by score (without the candle part). Average return over the next month beyond the index:

| Score group | 1 (weakest) | 2 | 3 | 4 | 5 (strongest) |
|---|---:|---:|---:|---:|---:|
| Next month vs index | -0.37% | -0.40% | -0.65% | -0.37% | +0.61% |

The strongest group beat the weakest in 55% of months (average gap +0.98% a month).

