# Philippines (PSE) — market guide

Data up to **Tue 22 Dec 2026**. Generated 22 Dec 2026.

> This is an automated technical analysis of past prices, not licensed financial advice. Signals are probabilities, not certainties. Check the company news and fundamentals and size every position so a stop-out is affordable.

## The market: Downtrend

Most stocks fall with the market in a downtrend. Expect bigger swings and consider buying smaller amounts.

| | |
|---|---|
| PSEi | 5,573.63 |
| vs 50-day average | -1.0% |
| vs 200-day average | -5.5% |
| 1 month / 3 months / 12 months | -0.4% / -7.4% / -4.5% |
| RSI (14) | 49 |
| Candles (last 3 days) | bullish marubozu |
| Stocks above their 200-day average | 25% |

PSEi before the first recorded real value is rebuilt from the AETF PSEi-tracker ETF, scaled to index points.

## Buy candidates

Liquid stocks with a score of 70 or more, above their 200-day average, not overextended (RSI ≤ 75, at most 30% above the 50-day average) and not too erratic (average daily range at most 5% of the price), above the 50-day average and within 20% of the 1-year high. Hold while the score stays at 60 or more; sell when it drops below at a month-end. These are the rules tested in [the back-test](backtest_ph.md).

**The market is in a downtrend.** In the back-test, buying anyway did better than waiting (waiting missed the rebounds), but expect bigger swings: consider smaller amounts.

### Outside shocks

**Shock rule ON since 2026-08-20.** Sell everything except mining, power and food stocks, and park the cash in a money-market fund or T-bills while you wait. The gauges have been calm for 17 trading days; the rule clears after 10 calm days with the PSEi back above its 50-day average.

Setting: sell everything except mining, power and food stocks; the list below shows only those.

News warning (peso): Philippine Peso Hits Record Low of 64.237 per Dollar Ahead of Holiday Week - BigGo Finance · Peso slumps to fresh record low - Philstar.com · PESO HITS NEW ALL-TIME LOW

The Philippine peso sinks to a fresh all-time low of P64.23 against the US dollar on Monday, December 21, 2026. - Facebook

Stocks that closed at the day's high on a wide range (candle Rule 1) are left off the list today: they fell within 10 days about 60% of the time.

None today.

**How much to buy.** Split the money you set aside for PSE stocks into 10 equal parts and put one part in each pick, working down the list as you have free parts: with ₱100,000 that is ₱10,000 a stock. Holding fewer stocks made the swings bigger without raising the return in [the back-test](backtest_ph.md). *Min. buy* is the cost of one PSE board lot, the smallest amount you can buy. Run the portfolio command with your cash in portfolio.csv to get share counts.

P/E, P/B, ROE (return on equity), profit growth and dividend yield come from the companies' latest reports (PSE Edge; dividend yield is cash dividends with an ex-date in the last 12 months divided by the price). They are shown for context and are not part of the score yet. A loss or a very high P/E is worth a closer look before buying.

## Avoid

Liquid stocks with the weakest scores: falling trend and lagging the market. If you own one, check it in the portfolio section.

| Stock | Name | Close | Min. buy | Score | 3 mo | 12 mo | RSI | P/E | P/B | ROE | Profit growth | Div yield | Recent candles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| SCC | Semirara Mining and Power Corpor | ₱8.11 | ₱811 | 6 | -55% | -72% | 32 | 2.5 | 0.5 | +21% | +11% | 0.0% | hammer |
| DMC | DMCI Holdings, Inc. | ₱5.29 | ₱529 | 12 | -35% | -49% | 28 | 4.4 | 0.6 | +14% | +27% | 5.4% |  |
| RCR | RL Commercial REIT, Inc. | ₱5.60 | ₱560 | 13 | -19% | -30% | 37 | 11.9 | 0.7 | +6% | +38% | 7.7% | bearish marubozu, bullish engulfing, bullish marubozu |
| PLUS | DigiPlus Interactive Corp. | ₱5.35 | ₱535 | 16 | -39% | -76% | 49 | 2.0 | 0.5 | +24% | -12% | 16.6% | bullish marubozu, bullish harami |
| CREIT | Citicore Energy REIT Corp. | ₱2.68 | ₱2,680 | 18 | -5% | -27% | 40 | 12.4 | 3.8 | +30% | -0% | 7.6% |  |
| CEB | Cebu Air, Inc. | ₱19.88 | ₱1,988 | 19 | -9% | -38% | 39 | loss | 3.0 | -255% | -236% | 0.0% | bullish engulfing |
| MBT | Metropolitan Bank & Trust Compan | ₱61.00 | ₱610 | 21 | +1% | -6% | 47 | 5.6 | 0.7 | +12% | -3% | 8.0% | bearish marubozu, bullish engulfing, bullish marubozu |
| CNVRG | Converge Information and Communi | ₱7.95 | ₱795 | 21 | -11% | -48% | 41 | 5.1 | 0.8 | +16% | -9% | 6.1% | bullish engulfing |
| AREIT | AREIT, Inc. | ₱31.50 | ₱3,150 | 22 | -18% | -26% | 32 | – | 0.8 | – | +31% | 7.8% | inverted hammer, bullish harami |
| BDO | BDO Unibank, Inc. | ₱119.20 | ₱1,192 | 24 | +5% | -3% | 45 | 7.4 | 1.0 | +13% | +1% | 4.5% | dragonfly doji |
| GTCAP | GT Capital Holdings, Inc. | ₱418.00 | ₱4,180 | 24 | -1% | -25% | 40 | 3.0 | 0.3 | +10% | -10% | 3.4% |  |
| MRC | MRC Allied, Inc. | ₱0.57 | ₱570 | 25 | -15% | -34% | 49 | – | 0.5 | – | n/m | 0.0% |  |

## Signals that have worked here

From the history study ([full table](signals_ph.md)). Only these count in the score.

- **breakout 52w high** (up): +0.83% vs the index over 10 days, right way 48% of 3,588 times — works as expected
- **bullish marubozu** (up): -0.21% vs the index over 10 days, right way 43% of 8,036 times — works in reverse
- **bullish engulfing** (up): -0.27% vs the index over 10 days, right way 44% of 5,387 times — works in reverse
- **macd cross up** (up): -0.28% vs the index over 10 days, right way 44% of 8,732 times — works in reverse
- **hammer** (up): -0.62% vs the index over 10 days, right way 44% of 4,817 times — works in reverse
- **dragonfly doji** (up): -0.67% vs the index over 10 days, right way 42% of 2,557 times — works in reverse
- **morning star** (up): -1.24% vs the index over 10 days, right way 36% of 459 times — works in reverse
- **three white soldiers** (up): -1.65% vs the index over 10 days, right way 30% of 77 times — works in reverse
- **gravestone doji** (down): +0.69% vs the index over 10 days, right way 52% of 1,419 times — works in reverse
- **bearish marubozu** (down): +0.33% vs the index over 10 days, right way 49% of 10,022 times — works in reverse
- **hanging man** (down): -0.25% vs the index over 10 days, right way 56% of 6,037 times — works as expected

## Has the score worked?

Each past month-end (155 months), liquid stocks were split into five equal groups by score (without the candle part). Average return over the next month beyond the index:

| Score group | 1 (weakest) | 2 | 3 | 4 | 5 (strongest) |
|---|---:|---:|---:|---:|---:|
| Next month vs index | -0.37% | -0.40% | -0.65% | -0.37% | +0.61% |

The strongest group beat the weakest in 55% of months (average gap +0.98% a month).

