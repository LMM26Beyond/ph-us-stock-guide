# Which signals work: US stocks

Tested on 4,824 stocks, Nov 2016 to Dec 2026, liquid stocks only. **Excess** is the stock's return minus the market index's over the same days, compared with an ordinary day. **Right way** is how often the stock beat (bullish) or trailed (bearish) the index over the next 10 trading days; a coin flip is 50%.

A signal is called *working* only if it appeared at least 30 times, its result is statistically clear (|t| ≥ 2, counting each day once), and it points the same way in both halves of the history.

| Signal | Expects | Count | Excess 5d | Excess 10d | Excess 20d | Right way 10d | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| piercing line | up | 28,041 | +0.17% | +0.22% | +0.38% | 48% | +0.7 | no reliable edge |
| bullish marubozu | up | 84,090 | +0.03% | +0.10% | +0.11% | 47% | -1.7 | no reliable edge |
| bullish harami | up | 146,738 | +0.10% | +0.07% | +0.22% | 48% | +1.0 | no reliable edge |
| morning star | up | 8,200 | -0.14% | +0.03% | -0.02% | 47% | -0.9 | no reliable edge |
| dragonfly doji | up | 12,256 | -0.04% | +0.02% | +0.12% | 48% | -0.0 | no reliable edge |
| hammer | up | 78,987 | +0.06% | +0.02% | +0.10% | 47% | -0.2 | no reliable edge |
| breakout 52w high | up | 122,067 | -0.06% | +0.00% | +0.05% | 47% | -3.9 | no reliable edge |
| macd cross up | up | 212,755 | -0.09% | -0.00% | +0.04% | 47% | -1.8 | no reliable edge |
| bullish engulfing | up | 104,295 | +0.06% | -0.02% | -0.02% | 47% | -2.5 | no reliable edge |
| rsi oversold exit | up | 66,927 | -0.05% | -0.12% | -0.10% | 48% | -3.6 | works in reverse |
| inverted hammer | up | 80,193 | -0.05% | -0.19% | -0.15% | 47% | -3.0 | no reliable edge |
| three white soldiers | up | 1,142 | -0.45% | -0.23% | -0.78% | 45% | +0.6 | no reliable edge |
| golden cross | up | 15,612 | -0.04% | -0.28% | -0.41% | 47% | -3.4 | works in reverse |
| volume surge up | up | 90,878 | -1.02% | -1.40% | -1.82% | 44% | -16.2 | works in reverse |
| death cross | down | 16,180 | +0.12% | +0.16% | +0.41% | 52% | +0.6 | no reliable edge |
| bearish engulfing | down | 134,984 | +0.05% | +0.14% | +0.08% | 52% | -0.8 | no reliable edge |
| evening star | down | 9,637 | +0.03% | +0.12% | +0.17% | 53% | -0.1 | no reliable edge |
| dark cloud cover | down | 35,209 | +0.05% | +0.10% | +0.11% | 53% | -1.4 | no reliable edge |
| hanging man | down | 91,310 | +0.01% | +0.09% | +0.13% | 53% | -1.0 | no reliable edge |
| bearish marubozu | down | 88,634 | +0.08% | +0.09% | +0.11% | 53% | -0.2 | no reliable edge |
| macd cross down | down | 215,236 | +0.08% | +0.06% | +0.05% | 53% | +0.7 | no reliable edge |
| three black crows | down | 1,682 | -0.01% | +0.02% | -0.30% | 53% | -1.5 | no reliable edge |
| bearish harami | down | 130,652 | -0.08% | -0.05% | -0.20% | 53% | -4.2 | no reliable edge |
| gravestone doji | down | 12,653 | -0.09% | -0.07% | -0.23% | 52% | -2.8 | no reliable edge |
| shooting star | down | 84,515 | -0.12% | -0.10% | -0.28% | 53% | -1.8 | no reliable edge |
| rsi overbought exit | down | 100,015 | -0.08% | -0.17% | -0.36% | 53% | -6.3 | works as expected |
| breakdown 52w low | down | 66,041 | -0.12% | -0.21% | -0.17% | 51% | -6.7 | works as expected |
| volume surge down | down | 83,445 | -0.23% | -0.36% | -0.43% | 53% | -4.2 | works as expected |

Past results do not guarantee future ones. Survivorship: stocks that were delisted are missing from the data, which flatters long-run returns a little.
