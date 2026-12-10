# Philippines (PSE) — market guide

Data up to **Thu 10 Dec 2026**. Generated 10 Dec 2026.

> This is an automated technical analysis of past prices, not licensed financial advice. Signals are probabilities, not certainties. Check the company news and fundamentals and size every position so a stop-out is affordable.

## The market: Downtrend

Most stocks fall with the market in a downtrend. Expect bigger swings and consider buying smaller amounts.

| | |
|---|---|
| PSEi | 5,646.63 |
| vs 50-day average | -0.1% |
| vs 200-day average | -4.5% |
| 1 month / 3 months / 12 months | +0.4% / -5.8% / -1.4% |
| RSI (14) | 53 |
| Candles (last 3 days) | none |
| Stocks above their 200-day average | 30% |

PSEi before the first recorded real value is rebuilt from the AETF PSEi-tracker ETF, scaled to index points.

## Buy candidates

Liquid stocks with a score of 70 or more, above their 200-day average, not overextended (RSI ≤ 75, at most 30% above the 50-day average) and not too erratic (average daily range at most 5% of the price). Hold while the score stays at 60 or more; sell when it drops below at a month-end. These are the rules tested in [the back-test](backtest_ph.md).

**The market is in a downtrend.** In the back-test, buying anyway did better than waiting (waiting missed the rebounds), but expect bigger swings: consider smaller amounts.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| PNB | Philippine National Bank | ₱86.00 | ₱860 | 85 | +12% | +57% | 63 | 4.6 | 0.5 | +11% | +15% | 5.2% |  |
| APX | Apex Mining Co., Inc. | ₱16.50 | ₱1,650 | 84 | -2% | +65% | 55 | 10.3 | 3.3 | +32% | +40% | 3.8% |  |
| DD | DoubleDragon Corporation | ₱12.50 | ₱1,250 | 77 | +4% | +31% | 45 | loss | 0.6 | -1% | +4% | 0.0% | inverted hammer, bearish marubozu |

**How much to buy.** Split the money you set aside for PSE stocks into 10 equal parts and put one part in each pick, working down the list as you have free parts: with ₱100,000 that is ₱10,000 a stock. Holding fewer stocks made the swings bigger without raising the return in [the back-test](backtest_ph.md). *Min. buy* is the cost of one PSE board lot, the smallest amount you can buy. Run the portfolio command with your cash in portfolio.csv to get share counts.

P/E, P/B, ROE (return on equity), profit growth and dividend yield come from the companies' latest reports (PSE Edge; dividend yield is cash dividends with an ex-date in the last 12 months divided by the price). They are shown for context and are not part of the score yet. A loss or a very high P/E is worth a closer look before buying.

## Avoid

Liquid stocks with the weakest scores: falling trend and lagging the market. If you own one, check it in the portfolio section.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CNVRG | Converge Information and Communi | ₱8.00 | ₱800 | 10 | -12% | -47% | 37 | 5.1 | 0.8 | +16% | -9% | 6.3% | bullish engulfing |
| GSMI | Ginebra San Miguel,  Inc. | ₱203.80 | ₱2,038 | 15 | -12% | -31% | 38 | 6.7 | 2.1 | +32% | +4% | 7.6% |  |
| TEL | PLDT Inc. | ₱938.00 | ₱9,380 | 16 | -17% | -28% | 36 | 7.1 | 1.5 | +22% | -8% | 10.2% | bullish marubozu |
| MRC | MRC Allied, Inc. | ₱0.57 | ₱570 | 20 | -19% | -39% | 46 | – | 0.5 | – | n/m | 0.0% | bullish marubozu |
| ALI | Ayala Land, Inc. | ₱12.90 | ₱1,290 | 20 | -14% | -39% | 31 | 5.0 | 0.5 | +10% | -18% | 5.6% | bullish harami |
| GLO | Globe Telecom, Inc. | ₱1,243.00 | ₱6,215 | 21 | -21% | -21% | 31 | 8.1 | 1.1 | +13% | -7% | 8.3% |  |
| SCC | Semirara Mining and Power Corpor | ₱9.30 | ₱930 | 21 | -48% | -68% | 41 | 3.0 | 0.6 | +21% | +11% | 0.0% |  |
| AREIT | AREIT, Inc. | ₱33.00 | ₱3,300 | 21 | -11% | -24% | 34 | – | 0.9 | – | +31% | 8.0% | bullish harami |
| SMPH | SM Prime Holdings, Inc. | ₱16.00 | ₱1,600 | 22 | -13% | -25% | 40 | 10.2 | 1.0 | +10% | -5% | 2.6% | bearish engulfing |
| DMC | DMCI Holdings, Inc. | ₱6.10 | ₱610 | 23 | -23% | -41% | 39 | 4.5 | 0.6 | +14% | +27% | 4.8% |  |
| BLOOM | Bloomberry Resorts Corporation | ₱1.68 | ₱1,680 | 24 | -28% | -42% | 37 | loss | 0.3 | -6% | n/m | 0.0% | hanging man, bullish engulfing, inverted hammer |
| RCR | RL Commercial REIT, Inc. | ₱5.96 | ₱596 | 25 | -12% | -23% | 48 | 12.1 | 0.7 | +6% | +38% | 7.9% | bullish engulfing |

## Signals that have worked here

From the history study ([full table](signals_ph.md)). Only these count in the score.

- **breakout 52w high** (up): +0.84% vs the index over 10 days, right way 48% of 3,586 times — works as expected
- **bullish marubozu** (up): -0.21% vs the index over 10 days, right way 43% of 8,028 times — works in reverse
- **bullish engulfing** (up): -0.27% vs the index over 10 days, right way 44% of 5,383 times — works in reverse
- **macd cross up** (up): -0.28% vs the index over 10 days, right way 44% of 8,723 times — works in reverse
- **piercing line** (up): -0.34% vs the index over 10 days, right way 47% of 530 times — works in reverse
- **hammer** (up): -0.62% vs the index over 10 days, right way 44% of 4,812 times — works in reverse
- **dragonfly doji** (up): -0.67% vs the index over 10 days, right way 42% of 2,554 times — works in reverse
- **morning star** (up): -1.22% vs the index over 10 days, right way 36% of 458 times — works in reverse
- **three white soldiers** (up): -1.66% vs the index over 10 days, right way 30% of 77 times — works in reverse
- **gravestone doji** (down): +0.70% vs the index over 10 days, right way 52% of 1,414 times — works in reverse
- **bearish marubozu** (down): +0.33% vs the index over 10 days, right way 49% of 10,001 times — works in reverse
- **hanging man** (down): -0.25% vs the index over 10 days, right way 56% of 6,021 times — works as expected

## Has the score worked?

Each past month-end (155 months), liquid stocks were split into five equal groups by score (without the candle part). Average return over the next month beyond the index:

| Score group | 1 (weakest) | 2 | 3 | 4 | 5 (strongest) |
|---|---:|---:|---:|---:|---:|
| Next month vs index | -0.36% | -0.40% | -0.66% | -0.37% | +0.60% |

The strongest group beat the weakest in 55% of months (average gap +0.97% a month).

