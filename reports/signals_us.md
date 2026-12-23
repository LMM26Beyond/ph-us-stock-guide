# Which signals work: US stocks

Tested on 4,813 stocks, Nov 2016 to Dec 2026, liquid stocks only. **Excess** is the stock's return minus the market index's over the same days, compared with an ordinary day. **Right way** is how often the stock beat (bullish) or trailed (bearish) the index over the next 10 trading days; a coin flip is 50%.

A signal is called *working* only if it appeared at least 30 times, its result is statistically clear (|t| ≥ 2, counting each day once), and it points the same way in both halves of the history.

| Signal | Expects | Count | Excess 5d | Excess 10d | Excess 20d | Right way 10d | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| piercing line | up | 27,954 | +0.17% | +0.22% | +0.37% | 48% | +0.7 | no reliable edge |
| bullish marubozu | up | 83,789 | +0.03% | +0.11% | +0.11% | 47% | -1.7 | no reliable edge |
| bullish harami | up | 146,328 | +0.10% | +0.07% | +0.22% | 48% | +1.0 | no reliable edge |
| dragonfly doji | up | 12,186 | -0.06% | +0.01% | +0.11% | 48% | -0.0 | no reliable edge |
| hammer | up | 78,552 | +0.05% | +0.01% | +0.10% | 47% | -0.3 | no reliable edge |
| morning star | up | 8,123 | -0.15% | +0.00% | -0.02% | 47% | -0.9 | no reliable edge |
| macd cross up | up | 211,269 | -0.09% | +0.00% | +0.05% | 47% | -1.8 | no reliable edge |
| breakout 52w high | up | 121,856 | -0.06% | +0.00% | +0.04% | 47% | -3.9 | no reliable edge |
| bullish engulfing | up | 103,720 | +0.06% | -0.02% | -0.02% | 47% | -2.5 | no reliable edge |
| rsi oversold exit | up | 66,364 | -0.08% | -0.14% | -0.12% | 47% | -3.6 | works in reverse |
| inverted hammer | up | 79,993 | -0.05% | -0.19% | -0.16% | 47% | -3.0 | no reliable edge |
| three white soldiers | up | 1,123 | -0.44% | -0.21% | -0.68% | 45% | +0.7 | no reliable edge |
| golden cross | up | 15,553 | -0.04% | -0.28% | -0.40% | 47% | -3.4 | works in reverse |
| volume surge up | up | 90,670 | -1.01% | -1.40% | -1.82% | 44% | -16.2 | works in reverse |
| death cross | down | 16,098 | +0.11% | +0.15% | +0.41% | 52% | +0.6 | no reliable edge |
| bearish engulfing | down | 134,598 | +0.05% | +0.14% | +0.09% | 52% | -0.9 | no reliable edge |
| evening star | down | 9,600 | +0.03% | +0.12% | +0.17% | 52% | -0.1 | no reliable edge |
| dark cloud cover | down | 35,158 | +0.06% | +0.10% | +0.11% | 53% | -1.5 | no reliable edge |
| bearish marubozu | down | 88,445 | +0.08% | +0.09% | +0.11% | 53% | -0.3 | no reliable edge |
| hanging man | down | 91,008 | +0.01% | +0.09% | +0.13% | 53% | -1.0 | no reliable edge |
| macd cross down | down | 214,878 | +0.08% | +0.05% | +0.05% | 53% | +0.6 | no reliable edge |
| three black crows | down | 1,681 | -0.01% | +0.02% | -0.31% | 53% | -1.4 | no reliable edge |
| bearish harami | down | 130,276 | -0.08% | -0.05% | -0.20% | 53% | -4.3 | no reliable edge |
| gravestone doji | down | 12,616 | -0.09% | -0.07% | -0.22% | 52% | -2.8 | no reliable edge |
| shooting star | down | 84,287 | -0.12% | -0.10% | -0.28% | 53% | -1.8 | no reliable edge |
| rsi overbought exit | down | 99,898 | -0.08% | -0.16% | -0.36% | 53% | -6.3 | works as expected |
| breakdown 52w low | down | 65,942 | -0.12% | -0.21% | -0.18% | 51% | -6.8 | works as expected |
| volume surge down | down | 83,301 | -0.23% | -0.35% | -0.43% | 53% | -4.1 | works as expected |

Past results do not guarantee future ones. Survivorship: stocks that were delisted are missing from the data, which flatters long-run returns a little.
