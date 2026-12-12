# Which signals work: US stocks

Tested on 4,804 stocks, Nov 2016 to Dec 2026, liquid stocks only. **Excess** is the stock's return minus the market index's over the same days, compared with an ordinary day. **Right way** is how often the stock beat (bullish) or trailed (bearish) the index over the next 10 trading days; a coin flip is 50%.

A signal is called *working* only if it appeared at least 30 times, its result is statistically clear (|t| ≥ 2, counting each day once), and it points the same way in both halves of the history.

| Signal | Expects | Count | Excess 5d | Excess 10d | Excess 20d | Right way 10d | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| piercing line | up | 27,883 | +0.17% | +0.22% | +0.38% | 48% | +0.7 | no reliable edge |
| bullish marubozu | up | 83,723 | +0.03% | +0.11% | +0.11% | 47% | -1.6 | no reliable edge |
| bullish harami | up | 145,849 | +0.10% | +0.07% | +0.22% | 47% | +1.0 | no reliable edge |
| morning star | up | 8,105 | -0.15% | +0.02% | -0.01% | 47% | -0.8 | no reliable edge |
| dragonfly doji | up | 12,156 | -0.05% | +0.01% | +0.10% | 48% | -0.1 | no reliable edge |
| breakout 52w high | up | 121,797 | -0.05% | +0.01% | +0.05% | 47% | -3.6 | no reliable edge |
| hammer | up | 78,283 | +0.05% | +0.01% | +0.09% | 47% | -0.3 | no reliable edge |
| macd cross up | up | 211,033 | -0.08% | +0.01% | +0.05% | 47% | -1.8 | no reliable edge |
| bullish engulfing | up | 103,389 | +0.05% | -0.02% | -0.02% | 47% | -2.5 | no reliable edge |
| rsi oversold exit | up | 66,236 | -0.07% | -0.13% | -0.12% | 47% | -3.5 | works in reverse |
| inverted hammer | up | 79,387 | -0.04% | -0.19% | -0.14% | 47% | -2.9 | no reliable edge |
| three white soldiers | up | 1,122 | -0.44% | -0.21% | -0.66% | 45% | +0.6 | no reliable edge |
| golden cross | up | 15,518 | -0.04% | -0.27% | -0.40% | 47% | -3.4 | works in reverse |
| volume surge up | up | 90,530 | -1.01% | -1.39% | -1.82% | 44% | -16.2 | works in reverse |
| death cross | down | 16,005 | +0.11% | +0.15% | +0.41% | 52% | +0.7 | no reliable edge |
| bearish engulfing | down | 134,331 | +0.06% | +0.14% | +0.09% | 52% | -0.9 | no reliable edge |
| evening star | down | 9,589 | +0.04% | +0.12% | +0.17% | 53% | -0.1 | no reliable edge |
| dark cloud cover | down | 35,102 | +0.06% | +0.10% | +0.11% | 53% | -1.5 | no reliable edge |
| hanging man | down | 90,846 | +0.01% | +0.10% | +0.14% | 53% | -0.9 | no reliable edge |
| bearish marubozu | down | 88,046 | +0.08% | +0.09% | +0.11% | 53% | -0.2 | no reliable edge |
| macd cross down | down | 213,362 | +0.08% | +0.05% | +0.04% | 53% | +0.7 | no reliable edge |
| three black crows | down | 1,671 | -0.01% | +0.02% | -0.28% | 53% | -1.5 | no reliable edge |
| bearish harami | down | 130,085 | -0.07% | -0.05% | -0.19% | 53% | -4.2 | no reliable edge |
| gravestone doji | down | 12,590 | -0.09% | -0.06% | -0.22% | 52% | -2.8 | no reliable edge |
| shooting star | down | 84,102 | -0.11% | -0.10% | -0.28% | 53% | -1.8 | no reliable edge |
| rsi overbought exit | down | 99,669 | -0.08% | -0.16% | -0.37% | 53% | -6.3 | works as expected |
| breakdown 52w low | down | 65,070 | -0.14% | -0.25% | -0.21% | 51% | -6.8 | works as expected |
| volume surge down | down | 83,018 | -0.23% | -0.36% | -0.44% | 53% | -4.1 | works as expected |

Past results do not guarantee future ones. Survivorship: stocks that were delisted are missing from the data, which flatters long-run returns a little.
