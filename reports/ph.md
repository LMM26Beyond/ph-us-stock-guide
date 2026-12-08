# Philippines (PSE) — market guide

Data up to **Mon 07 Dec 2026**. Generated 08 Dec 2026.

> This is an automated technical analysis of past prices, not licensed financial advice. Signals are probabilities, not certainties. Check the company news and fundamentals and size every position so a stop-out is affordable.

## The market: Downtrend

Most stocks fall with the market in a downtrend. Expect bigger swings and consider buying smaller amounts.

| | |
|---|---|
| PSEi | 5,608.30 |
| vs 50-day average | -0.9% |
| vs 200-day average | -5.3% |
| 1 month / 3 months / 12 months | -1.7% / -6.4% / +1.2% |
| RSI (14) | 51 |
| Candles (last 3 days) | bearish harami, bullish marubozu |
| Stocks above their 200-day average | 23% |

PSEi before the first recorded real value is rebuilt from the AETF PSEi-tracker ETF, scaled to index points.

## Buy candidates

Liquid stocks with a score of 70 or more, above their 200-day average, not overextended (RSI ≤ 75, at most 30% above the 50-day average) and not too erratic (average daily range at most 5% of the price). Hold while the score stays at 60 or more; sell when it drops below at a month-end. These are the rules tested in [the back-test](backtest_ph.md).

**The market is in a downtrend.** In the back-test, buying anyway did better than waiting (waiting missed the rebounds), but expect bigger swings: consider smaller amounts.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| PNB | Philippine National Bank | ₱86.75 | ₱868 | 91 | +13% | +58% | 65 | 4.6 | 0.5 | +11% | +15% | 5.2% | bearish engulfing, bearish marubozu |
| APX | Apex Mining Co., Inc. | ₱16.50 | ₱1,650 | 83 | -5% | +81% | 55 | 10.3 | 3.3 | +32% | +40% | 3.8% |  |
| DD | DoubleDragon Corporation | ₱12.80 | ₱1,280 | 79 | +7% | +33% | 53 | loss | 0.6 | -1% | +4% | 0.0% | inverted hammer, bearish marubozu |

**How much to buy.** Split the money you set aside for PSE stocks into 10 equal parts and put one part in each pick, working down the list as you have free parts: with ₱100,000 that is ₱10,000 a stock. Holding fewer stocks made the swings bigger without raising the return in [the back-test](backtest_ph.md). *Min. buy* is the cost of one PSE board lot, the smallest amount you can buy. Run the portfolio command with your cash in portfolio.csv to get share counts.

P/E, P/B, ROE (return on equity), profit growth and dividend yield come from the companies' latest reports (PSE Edge; dividend yield is cash dividends with an ex-date in the last 12 months divided by the price). They are shown for context and are not part of the score yet. A loss or a very high P/E is worth a closer look before buying.

## Avoid

Liquid stocks with the weakest scores: falling trend and lagging the market. If you own one, check it in the portfolio section.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CNVRG | Converge Information and Communi | ₱7.90 | ₱790 | 10 | -14% | -47% | 33 | 5.1 | 0.8 | +16% | -9% | 6.3% | bullish engulfing |
| GSMI | Ginebra San Miguel,  Inc. | ₱204.00 | ₱2,040 | 16 | -12% | -32% | 38 | 6.7 | 2.1 | +32% | +4% | 7.6% |  |
| PLUS | DigiPlus Interactive Corp. | ₱5.50 | ₱550 | 16 | -41% | -80% | 48 | 2.1 | 0.5 | +24% | -12% | 16.9% | bullish engulfing |
| ALI | Ayala Land, Inc. | ₱12.70 | ₱1,270 | 19 | -16% | -41% | 26 | 5.0 | 0.5 | +10% | -18% | 5.6% | bullish harami |
| MRC | MRC Allied, Inc. | ₱0.56 | ₱560 | 20 | -21% | -40% | 42 | – | 0.5 | – | n/m | 0.0% | bullish marubozu |
| TEL | PLDT Inc. | ₱901.00 | ₱9,010 | 21 | -21% | -31% | 24 | 7.1 | 1.5 | +22% | -8% | 10.2% | bullish harami |
| SCC | Semirara Mining and Power Corpor | ₱9.30 | ₱930 | 21 | -47% | -68% | 41 | 3.0 | 0.6 | +21% | +11% | 0.0% |  |
| AREIT | AREIT, Inc. | ₱32.70 | ₱3,270 | 21 | -12% | -27% | 30 | – | 0.9 | – | +31% | 8.0% | bullish harami, inverted hammer, bullish harami |
| SMPH | SM Prime Holdings, Inc. | ₱16.00 | ₱1,600 | 22 | -12% | -28% | 40 | 10.2 | 1.0 | +10% | -5% | 2.6% | bearish engulfing, bullish harami |
| FB | San Miguel Food and Beverage, In | ₱44.30 | ₱4,430 | 23 | -5% | -15% | 49 | 9.2 | 1.9 | +21% | -9% | 10.8% | bullish harami |
| DMC | DMCI Holdings, Inc. | ₱6.07 | ₱607 | 23 | -23% | -42% | 38 | 4.5 | 0.6 | +14% | +27% | 4.8% |  |
| BLOOM | Bloomberry Resorts Corporation | ₱1.69 | ₱1,690 | 24 | -27% | -40% | 39 | loss | 0.3 | -6% | n/m | 0.0% | bullish engulfing, inverted hammer |
| RCR | RL Commercial REIT, Inc. | ₱5.96 | ₱596 | 24 | -13% | -27% | 48 | 12.1 | 0.7 | +6% | +38% | 7.9% | bullish engulfing, bullish harami |
| KEEPR | The Keepers Holdings, Inc. | ₱1.49 | ₱1,490 | 24 | -20% | -36% | 22 | – | – | – | – | 7.8% | bearish marubozu |
| JGS | JG Summit Holdings, Inc. | ₱16.78 | ₱1,678 | 25 | -20% | -24% | 48 | loss | 0.4 | -33% | -33% | 2.7% |  |

## Signals that have worked here

From the history study ([full table](signals_ph.md)). Only these count in the score.

- **breakout 52w high** (up): +0.84% vs the index over 10 days, right way 48% of 3,585 times — works as expected
- **bullish marubozu** (up): -0.21% vs the index over 10 days, right way 43% of 8,023 times — works in reverse
- **bullish engulfing** (up): -0.27% vs the index over 10 days, right way 44% of 5,380 times — works in reverse
- **macd cross up** (up): -0.28% vs the index over 10 days, right way 44% of 8,720 times — works in reverse
- **piercing line** (up): -0.34% vs the index over 10 days, right way 47% of 530 times — works in reverse
- **hammer** (up): -0.62% vs the index over 10 days, right way 44% of 4,811 times — works in reverse
- **dragonfly doji** (up): -0.67% vs the index over 10 days, right way 42% of 2,553 times — works in reverse
- **morning star** (up): -1.21% vs the index over 10 days, right way 36% of 458 times — works in reverse
- **three white soldiers** (up): -1.66% vs the index over 10 days, right way 30% of 77 times — works in reverse
- **gravestone doji** (down): +0.71% vs the index over 10 days, right way 52% of 1,413 times — works in reverse
- **bearish marubozu** (down): +0.33% vs the index over 10 days, right way 49% of 9,995 times — works in reverse
- **hanging man** (down): -0.25% vs the index over 10 days, right way 56% of 6,019 times — works as expected

## Has the score worked?

Each past month-end (154 months), liquid stocks were split into five equal groups by score (without the candle part). Average return over the next month beyond the index:

| Score group | 1 (weakest) | 2 | 3 | 4 | 5 (strongest) |
|---|---:|---:|---:|---:|---:|
| Next month vs index | -0.31% | -0.40% | -0.65% | -0.35% | +0.67% |

The strongest group beat the weakest in 56% of months (average gap +0.98% a month).

