# Which signals work: US stocks

Tested on 4,825 stocks, Nov 2016 to Dec 2026, liquid stocks only. **Excess** is the stock's return minus the market index's over the same days, compared with an ordinary day. **Right way** is how often the stock beat (bullish) or trailed (bearish) the index over the next 10 trading days; a coin flip is 50%.

A signal is called *working* only if it appeared at least 30 times, its result is statistically clear (|t| ≥ 2, counting each day once), and it points the same way in both halves of the history.

| Signal | Expects | Count | Excess 5d | Excess 10d | Excess 20d | Right way 10d | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| piercing line | up | 28,044 | +0.17% | +0.22% | +0.38% | 48% | +0.7 | no reliable edge |
| bullish marubozu | up | 84,133 | +0.03% | +0.10% | +0.10% | 47% | -1.7 | no reliable edge |
| bullish harami | up | 146,826 | +0.10% | +0.07% | +0.22% | 48% | +1.0 | no reliable edge |
| morning star | up | 8,201 | -0.14% | +0.03% | -0.02% | 47% | -0.9 | no reliable edge |
| dragonfly doji | up | 12,257 | -0.04% | +0.02% | +0.12% | 48% | -0.1 | no reliable edge |
| hammer | up | 78,995 | +0.06% | +0.02% | +0.10% | 47% | -0.2 | no reliable edge |
| breakout 52w high | up | 122,107 | -0.06% | +0.00% | +0.05% | 47% | -3.9 | no reliable edge |
| macd cross up | up | 212,935 | -0.09% | -0.00% | +0.04% | 47% | -1.8 | no reliable edge |
| bullish engulfing | up | 104,334 | +0.06% | -0.02% | -0.02% | 47% | -2.5 | no reliable edge |
| rsi oversold exit | up | 66,943 | -0.05% | -0.12% | -0.10% | 48% | -3.6 | works in reverse |
| inverted hammer | up | 80,220 | -0.04% | -0.19% | -0.15% | 47% | -3.0 | no reliable edge |
| three white soldiers | up | 1,142 | -0.45% | -0.23% | -0.78% | 45% | +0.6 | no reliable edge |
| golden cross | up | 15,618 | -0.04% | -0.28% | -0.40% | 47% | -3.4 | works in reverse |
| volume surge up | up | 90,909 | -1.02% | -1.40% | -1.82% | 44% | -16.3 | works in reverse |
| death cross | down | 16,193 | +0.12% | +0.16% | +0.41% | 52% | +0.6 | no reliable edge |
| bearish engulfing | down | 135,067 | +0.05% | +0.13% | +0.08% | 52% | -0.9 | no reliable edge |
| evening star | down | 9,638 | +0.03% | +0.12% | +0.17% | 53% | -0.2 | no reliable edge |
| dark cloud cover | down | 35,218 | +0.05% | +0.10% | +0.11% | 53% | -1.4 | no reliable edge |
| hanging man | down | 91,340 | +0.01% | +0.09% | +0.13% | 53% | -1.0 | no reliable edge |
| bearish marubozu | down | 88,668 | +0.08% | +0.09% | +0.11% | 53% | -0.2 | no reliable edge |
| macd cross down | down | 215,298 | +0.08% | +0.06% | +0.05% | 53% | +0.7 | no reliable edge |
| three black crows | down | 1,686 | -0.02% | +0.01% | -0.32% | 53% | -1.5 | no reliable edge |
| bearish harami | down | 130,764 | -0.08% | -0.05% | -0.20% | 53% | -4.2 | no reliable edge |
| gravestone doji | down | 12,674 | -0.10% | -0.07% | -0.23% | 52% | -2.8 | no reliable edge |
| shooting star | down | 84,633 | -0.12% | -0.11% | -0.28% | 53% | -1.8 | no reliable edge |
| rsi overbought exit | down | 100,023 | -0.08% | -0.16% | -0.36% | 53% | -6.3 | works as expected |
| breakdown 52w low | down | 66,058 | -0.12% | -0.21% | -0.17% | 51% | -6.8 | works as expected |
| volume surge down | down | 83,466 | -0.23% | -0.36% | -0.43% | 53% | -4.2 | works as expected |

Past results do not guarantee future ones. Survivorship: stocks that were delisted are missing from the data, which flatters long-run returns a little.
