# Philippines (PSE) — market guide

Data up to **Thu 17 Dec 2026**. Generated 18 Dec 2026.

> This is an automated technical analysis of past prices, not licensed financial advice. Signals are probabilities, not certainties. Check the company news and fundamentals and size every position so a stop-out is affordable.

## The market: Downtrend

Most stocks fall with the market in a downtrend. Expect bigger swings and consider buying smaller amounts.

| | |
|---|---|
| PSEi | 5,560.05 |
| vs 50-day average | -1.3% |
| vs 200-day average | -5.8% |
| 1 month / 3 months / 12 months | -2.5% / -8.5% / -3.4% |
| RSI (14) | 48 |
| Candles (last 3 days) | bullish marubozu |
| Stocks above their 200-day average | 21% |

PSEi before the first recorded real value is rebuilt from the AETF PSEi-tracker ETF, scaled to index points.

## Buy candidates

Liquid stocks with a score of 70 or more, above their 200-day average, not overextended (RSI ≤ 75, at most 30% above the 50-day average) and not too erratic (average daily range at most 5% of the price), above the 50-day average and within 20% of the 1-year high. Hold while the score stays at 60 or more; sell when it drops below at a month-end. These are the rules tested in [the back-test](backtest_ph.md).

**The market is in a downtrend.** In the back-test, buying anyway did better than waiting (waiting missed the rebounds), but expect bigger swings: consider smaller amounts.

### Outside shocks

**Shock rule ON since 2026-08-20.** Sell everything except mining, power and food stocks, and park the cash in a money-market fund or T-bills while you wait. The gauges have been calm for 15 trading days; the rule clears after 10 calm days with the PSEi back above its 50-day average.

Setting: sell everything except mining, power and food stocks; the list below shows only those.

Stocks that closed at the day's high on a wide range (candle Rule 1) are left off the list today: they fell within 10 days about 60% of the time.

None today.

**How much to buy.** Split the money you set aside for PSE stocks into 10 equal parts and put one part in each pick, working down the list as you have free parts: with ₱100,000 that is ₱10,000 a stock. Holding fewer stocks made the swings bigger without raising the return in [the back-test](backtest_ph.md). *Min. buy* is the cost of one PSE board lot, the smallest amount you can buy. Run the portfolio command with your cash in portfolio.csv to get share counts.

P/E, P/B, ROE (return on equity), profit growth and dividend yield come from the companies' latest reports (PSE Edge; dividend yield is cash dividends with an ex-date in the last 12 months divided by the price). They are shown for context and are not part of the score yet. A loss or a very high P/E is worth a closer look before buying.

## Avoid

Liquid stocks with the weakest scores: falling trend and lagging the market. If you own one, check it in the portfolio section.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RCR | RL Commercial REIT, Inc. | ₱5.82 | ₱582 | 20 | -14% | -27% | 43 | 12.1 | 0.7 | +6% | +38% | 7.8% |  |
| MRC | MRC Allied, Inc. | ₱0.57 | ₱570 | 20 | -14% | -31% | 49 | – | 0.5 | – | n/m | 0.0% | bullish marubozu |
| GTCAP | GT Capital Holdings, Inc. | ₱428.00 | ₱4,280 | 21 | -1% | -25% | 44 | 3.2 | 0.3 | +10% | -10% | 3.2% |  |
| PLUS | DigiPlus Interactive Corp. | ₱4.86 | ₱4,860 | 21 | -44% | -78% | 39 | 2.1 | 0.5 | +24% | -12% | 16.3% |  |
| SMPH | SM Prime Holdings, Inc. | ₱16.20 | ₱1,620 | 21 | -7% | -27% | 44 | 9.7 | 0.9 | +10% | -5% | 2.6% | inverted hammer |
| SCC | Semirara Mining and Power Corpor | ₱8.45 | ₱845 | 21 | -49% | -70% | 35 | 2.8 | 0.6 | +21% | +11% | 0.0% | bullish harami |
| AREIT | AREIT, Inc. | ₱32.00 | ₱3,200 | 22 | -14% | -25% | 32 | – | 0.9 | – | +31% | 7.8% | inverted hammer, bullish harami |
| DMC | DMCI Holdings, Inc. | ₱6.00 | ₱600 | 23 | -25% | -42% | 40 | 4.6 | 0.6 | +14% | +27% | 4.9% |  |
| MBT | Metropolitan Bank & Trust Compan | ₱61.00 | ₱610 | 25 | -2% | -8% | 46 | 5.7 | 0.7 | +12% | -3% | 8.2% |  |
| CNVRG | Converge Information and Communi | ₱7.83 | ₱783 | 25 | -15% | -51% | 35 | 5.3 | 0.9 | +16% | -9% | 6.1% |  |
| SECB | Security Bank Corporation | ₱59.20 | ₱592 | 25 | -7% | -14% | 38 | 3.9 | 0.3 | +8% | +1% | 5.0% |  |

## Signals that have worked here

From the history study ([full table](signals_ph.md)). Only these count in the score.

- **breakout 52w high** (up): +0.84% vs the index over 10 days, right way 48% of 3,587 times — works as expected
- **bullish marubozu** (up): -0.20% vs the index over 10 days, right way 43% of 8,032 times — works in reverse
- **bullish engulfing** (up): -0.27% vs the index over 10 days, right way 44% of 5,384 times — works in reverse
- **macd cross up** (up): -0.28% vs the index over 10 days, right way 44% of 8,730 times — works in reverse
- **hammer** (up): -0.62% vs the index over 10 days, right way 44% of 4,816 times — works in reverse
- **dragonfly doji** (up): -0.67% vs the index over 10 days, right way 42% of 2,556 times — works in reverse
- **morning star** (up): -1.24% vs the index over 10 days, right way 36% of 459 times — works in reverse
- **three white soldiers** (up): -1.66% vs the index over 10 days, right way 30% of 77 times — works in reverse
- **gravestone doji** (down): +0.68% vs the index over 10 days, right way 52% of 1,419 times — works in reverse
- **bearish marubozu** (down): +0.33% vs the index over 10 days, right way 49% of 10,019 times — works in reverse
- **hanging man** (down): -0.25% vs the index over 10 days, right way 56% of 6,036 times — works as expected

## Has the score worked?

Each past month-end (155 months), liquid stocks were split into five equal groups by score (without the candle part). Average return over the next month beyond the index:

| Score group | 1 (weakest) | 2 | 3 | 4 | 5 (strongest) |
|---|---:|---:|---:|---:|---:|
| Next month vs index | -0.37% | -0.40% | -0.65% | -0.37% | +0.61% |

The strongest group beat the weakest in 55% of months (average gap +0.98% a month).

