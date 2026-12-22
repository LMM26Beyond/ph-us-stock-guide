# Which signals work: Philippine stocks

Tested on 253 stocks, Sep 2009 to Dec 2026, liquid stocks only. **Excess** is the stock's return minus the market index's over the same days, compared with an ordinary day. **Right way** is how often the stock beat (bullish) or trailed (bearish) the index over the next 10 trading days; a coin flip is 50%.

A signal is called *working* only if it appeared at least 30 times, its result is statistically clear (|t| ≥ 2, counting each day once), and it points the same way in both halves of the history.

| Signal | Expects | Count | Excess 5d | Excess 10d | Excess 20d | Right way 10d | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| breakout 52w high | up | 3,588 | +0.66% | +0.83% | +1.88% | 48% | +3.7 | works as expected |
| golden cross | up | 744 | +0.32% | +0.22% | +0.08% | 48% | +0.7 | no reliable edge |
| inverted hammer | up | 6,082 | +0.17% | +0.12% | +0.01% | 50% | +0.6 | no reliable edge |
| volume surge up | up | 7,753 | -0.00% | +0.04% | +0.13% | 44% | -0.6 | no reliable edge |
| bullish harami | up | 5,757 | +0.02% | +0.02% | +0.14% | 48% | +0.1 | no reliable edge |
| rsi oversold exit | up | 2,953 | -0.10% | -0.09% | -0.02% | 46% | -2.1 | no reliable edge |
| bullish marubozu | up | 8,036 | -0.26% | -0.21% | -0.13% | 43% | -2.3 | works in reverse |
| bullish engulfing | up | 5,387 | -0.39% | -0.27% | -0.45% | 44% | -2.8 | works in reverse |
| macd cross up | up | 8,732 | -0.18% | -0.28% | -0.27% | 44% | -4.2 | works in reverse |
| piercing line | up | 530 | -0.18% | -0.33% | -0.53% | 47% | -2.0 | no reliable edge |
| hammer | up | 4,817 | -0.49% | -0.62% | -0.77% | 44% | -5.3 | works in reverse |
| dragonfly doji | up | 2,557 | -0.49% | -0.67% | -0.76% | 42% | -5.3 | works in reverse |
| morning star | up | 459 | -0.66% | -1.24% | -0.80% | 36% | -3.2 | works in reverse |
| three white soldiers | up | 77 | -1.62% | -1.65% | -1.94% | 30% | -2.3 | works in reverse |
| gravestone doji | down | 1,419 | +0.40% | +0.69% | +1.10% | 52% | +2.9 | works in reverse |
| evening star | down | 473 | +0.44% | +0.48% | +0.69% | 46% | +1.2 | no reliable edge |
| rsi overbought exit | down | 4,165 | +0.20% | +0.47% | +0.84% | 52% | +1.1 | no reliable edge |
| bearish marubozu | down | 10,022 | +0.32% | +0.33% | +0.29% | 49% | +4.6 | works in reverse |
| shooting star | down | 3,837 | +0.22% | +0.31% | +0.57% | 52% | +1.0 | no reliable edge |
| volume surge down | down | 5,733 | +0.34% | +0.22% | +0.28% | 49% | -0.4 | no reliable edge |
| bearish engulfing | down | 6,788 | +0.10% | +0.16% | +0.12% | 52% | +1.1 | no reliable edge |
| macd cross down | down | 9,287 | +0.04% | +0.12% | +0.03% | 51% | +1.6 | no reliable edge |
| bearish harami | down | 3,469 | -0.03% | +0.04% | +0.02% | 54% | +0.1 | no reliable edge |
| breakdown 52w low | down | 3,177 | -0.08% | +0.02% | +0.20% | 50% | +0.1 | no reliable edge |
| death cross | down | 610 | -0.04% | -0.04% | -0.08% | 54% | -0.1 | no reliable edge |
| dark cloud cover | down | 1,053 | +0.31% | -0.18% | -0.35% | 56% | -0.4 | no reliable edge |
| hanging man | down | 6,037 | -0.35% | -0.25% | -0.11% | 56% | -3.2 | works as expected |
| three black crows | down | 182 | +0.32% | -0.26% | +0.35% | 51% | -0.6 | no reliable edge |

Past results do not guarantee future ones. Survivorship: stocks that were delisted are missing from the data, which flatters long-run returns a little.
