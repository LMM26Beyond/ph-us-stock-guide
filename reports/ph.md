# Philippines (PSE) — market guide

Data up to **Wed 23 Dec 2026**. Generated 24 Dec 2026.

> This is an automated technical analysis of past prices, not licensed financial advice. Signals are probabilities, not certainties. Check the company news and fundamentals and size every position so a stop-out is affordable.

## The market: Downtrend

Most stocks fall with the market in a downtrend. Expect bigger swings and consider buying smaller amounts.

| | |
|---|---|
| PSEi | 5,662.67 |
| vs 50-day average | +0.6% |
| vs 200-day average | -3.9% |
| 1 month / 3 months / 12 months | +2.9% / -5.6% / -2.8% |
| RSI (14) | 54 |
| Candles (last 3 days) | none |
| Stocks above their 200-day average | 30% |

PSEi before the first recorded real value is rebuilt from the AETF PSEi-tracker ETF, scaled to index points.

## Buy candidates

Liquid stocks with a score of 70 or more, above their 200-day average, not overextended (RSI ≤ 75, at most 30% above the 50-day average) and not too erratic (average daily range at most 5% of the price), above the 50-day average and within 20% of the 1-year high. Hold while the score stays at 60 or more; sell when it drops below at a month-end. These are the rules tested in [the back-test](backtest_ph.md).

**The market is in a downtrend.** In the back-test, buying anyway did better than waiting (waiting missed the rebounds), but expect bigger swings: consider smaller amounts.

### Outside shocks

No outside shock: oil, the peso, the US fear index (VIX) and US rates are all calm (last shock cleared 2026-12-23).

Stocks that closed at the day's high on a wide range (candle Rule 1) are left off the list today: they fell within 10 days about 60% of the time.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| IMI | Integrated Micro-Electronics, In | ₱7.15 | ₱715 | 88 | -8% | +96% | 66 | – | – | – | – | 0.0% | shooting star |
| DD | DoubleDragon Corporation | ₱12.96 | ₱1,296 | 79 | +9% | +39% | 58 | loss | 0.6 | -1% | +4% | 0.0% | hanging man, three white soldiers |
| PNB | Philippine National Bank | ₱86.20 | ₱862 | 72 | +11% | +69% | 57 | 4.7 | 0.5 | +11% | +15% | 5.1% | bullish engulfing, bullish marubozu |

**How much to buy.** Split the money you set aside for PSE stocks into 10 equal parts and put one part in each pick, working down the list as you have free parts: with ₱100,000 that is ₱10,000 a stock. Holding fewer stocks made the swings bigger without raising the return in [the back-test](backtest_ph.md). *Min. buy* is the cost of one PSE board lot, the smallest amount you can buy. Run the portfolio command with your cash in portfolio.csv to get share counts.

P/E, P/B, ROE (return on equity), profit growth and dividend yield come from the companies' latest reports (PSE Edge; dividend yield is cash dividends with an ex-date in the last 12 months divided by the price). They are shown for context and are not part of the score yet. A loss or a very high P/E is worth a closer look before buying.

## Avoid

Liquid stocks with the weakest scores: falling trend and lagging the market. If you own one, check it in the portfolio section.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| DMC | DMCI Holdings, Inc. | ₱5.38 | ₱538 | 7 | -30% | -48% | 33 | 4.4 | 0.6 | +14% | +27% | 5.4% | bullish engulfing |
| PLUS | DigiPlus Interactive Corp. | ₱5.38 | ₱538 | 16 | -35% | -72% | 50 | 2.0 | 0.5 | +24% | -12% | 16.6% | bearish harami, bullish marubozu |
| CREIT | Citicore Energy REIT Corp. | ₱2.73 | ₱2,730 | 19 | -6% | -24% | 47 | 12.4 | 3.8 | +30% | -0% | 7.6% |  |
| SCC | Semirara Mining and Power Corpor | ₱8.78 | ₱878 | 21 | -46% | -69% | 44 | 2.5 | 0.5 | +21% | +11% | 0.0% |  |
| DITO | DITO CME Holdings Corp. | ₱0.47 | ₱4,700 | 22 | -24% | -27% | 53 | – | – | – | – | 0.0% | shooting star, bullish marubozu |
| CNVRG | Converge Information and Communi | ₱8.34 | ₱834 | 22 | -8% | -42% | 55 | 5.1 | 0.8 | +16% | -9% | 6.1% | bullish engulfing |
| KEEPR | The Keepers Holdings, Inc. | ₱1.48 | ₱1,480 | 23 | -20% | -36% | 32 | – | – | – | – | 8.3% | bullish engulfing |
| GTCAP | GT Capital Holdings, Inc. | ₱419.80 | ₱4,198 | 25 | +1% | -22% | 42 | 3.0 | 0.3 | +10% | -10% | 3.4% |  |
| MRC | MRC Allied, Inc. | ₱0.56 | ₱560 | 25 | -16% | -38% | 46 | – | 0.5 | – | n/m | 0.0% |  |
| SMC | San Miguel Corporation | ₱64.10 | ₱641 | 25 | +4% | -19% | 45 | 18.7 | 0.5 | +3% | -84% | 2.7% | bullish harami |
| TEL | PLDT Inc. | ₱942.00 | ₱9,420 | 25 | -17% | -28% | 45 | 7.0 | 1.5 | +22% | -8% | 10.1% | bearish harami, bullish marubozu |

## Signals that have worked here

From the history study ([full table](signals_ph.md)). Only these count in the score.

- **breakout 52w high** (up): +0.82% vs the index over 10 days, right way 48% of 3,589 times — works as expected
- **bullish marubozu** (up): -0.21% vs the index over 10 days, right way 43% of 8,037 times — works in reverse
- **bullish engulfing** (up): -0.27% vs the index over 10 days, right way 44% of 5,389 times — works in reverse
- **macd cross up** (up): -0.27% vs the index over 10 days, right way 44% of 8,733 times — works in reverse
- **hammer** (up): -0.62% vs the index over 10 days, right way 44% of 4,821 times — works in reverse
- **dragonfly doji** (up): -0.66% vs the index over 10 days, right way 42% of 2,559 times — works in reverse
- **morning star** (up): -1.24% vs the index over 10 days, right way 36% of 459 times — works in reverse
- **three white soldiers** (up): -1.65% vs the index over 10 days, right way 30% of 77 times — works in reverse
- **gravestone doji** (down): +0.69% vs the index over 10 days, right way 52% of 1,419 times — works in reverse
- **bearish marubozu** (down): +0.33% vs the index over 10 days, right way 49% of 10,026 times — works in reverse
- **hanging man** (down): -0.25% vs the index over 10 days, right way 56% of 6,039 times — works as expected

## Has the score worked?

Each past month-end (155 months), liquid stocks were split into five equal groups by score (without the candle part). Average return over the next month beyond the index:

| Score group | 1 (weakest) | 2 | 3 | 4 | 5 (strongest) |
|---|---:|---:|---:|---:|---:|
| Next month vs index | -0.37% | -0.40% | -0.65% | -0.37% | +0.61% |

The strongest group beat the weakest in 55% of months (average gap +0.98% a month).

