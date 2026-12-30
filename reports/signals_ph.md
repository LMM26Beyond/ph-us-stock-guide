# Which signals work: Philippine stocks

Tested on 254 stocks, Sep 2009 to Dec 2026, liquid stocks only. **Excess** is the stock's return minus the market index's over the same days, compared with an ordinary day. **Right way** is how often the stock beat (bullish) or trailed (bearish) the index over the next 10 trading days; a coin flip is 50%.

A signal is called *working* only if it appeared at least 30 times, its result is statistically clear (|t| ≥ 2, counting each day once), and it points the same way in both halves of the history.

| Signal | Expects | Count | Excess 5d | Excess 10d | Excess 20d | Right way 10d | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| breakout 52w high | up | 3,589 | +0.66% | +0.82% | +1.87% | 48% | +3.5 | works as expected |
| golden cross | up | 744 | +0.32% | +0.22% | +0.08% | 48% | +0.8 | no reliable edge |
| inverted hammer | up | 6,087 | +0.17% | +0.13% | +0.01% | 50% | +0.6 | no reliable edge |
| volume surge up | up | 7,756 | -0.00% | +0.03% | +0.13% | 44% | -0.7 | no reliable edge |
| bullish harami | up | 5,762 | +0.02% | +0.02% | +0.13% | 48% | +0.1 | no reliable edge |
| rsi oversold exit | up | 2,956 | -0.09% | -0.10% | -0.02% | 46% | -2.2 | no reliable edge |
| bullish marubozu | up | 8,038 | -0.26% | -0.21% | -0.13% | 43% | -2.3 | works in reverse |
| bullish engulfing | up | 5,389 | -0.39% | -0.27% | -0.45% | 44% | -2.8 | works in reverse |
| macd cross up | up | 8,733 | -0.17% | -0.27% | -0.26% | 44% | -4.2 | works in reverse |
| piercing line | up | 530 | -0.18% | -0.33% | -0.52% | 47% | -2.0 | no reliable edge |
| hammer | up | 4,824 | -0.49% | -0.62% | -0.77% | 44% | -5.3 | works in reverse |
| dragonfly doji | up | 2,560 | -0.49% | -0.67% | -0.76% | 42% | -5.3 | works in reverse |
| morning star | up | 459 | -0.66% | -1.24% | -0.79% | 36% | -3.2 | works in reverse |
| three white soldiers | up | 77 | -1.62% | -1.65% | -1.93% | 30% | -2.3 | works in reverse |
| gravestone doji | down | 1,419 | +0.40% | +0.69% | +1.11% | 52% | +2.9 | works in reverse |
| evening star | down | 473 | +0.44% | +0.49% | +0.69% | 46% | +1.2 | no reliable edge |
| rsi overbought exit | down | 4,165 | +0.20% | +0.47% | +0.85% | 52% | +1.1 | no reliable edge |
| bearish marubozu | down | 10,028 | +0.32% | +0.33% | +0.29% | 49% | +4.6 | works in reverse |
| shooting star | down | 3,837 | +0.22% | +0.31% | +0.58% | 52% | +1.0 | no reliable edge |
| volume surge down | down | 5,739 | +0.33% | +0.22% | +0.28% | 49% | -0.4 | no reliable edge |
| bearish engulfing | down | 6,790 | +0.10% | +0.16% | +0.13% | 52% | +1.1 | no reliable edge |
| macd cross down | down | 9,293 | +0.04% | +0.12% | +0.03% | 51% | +1.6 | no reliable edge |
| bearish harami | down | 3,469 | -0.03% | +0.05% | +0.02% | 54% | +0.2 | no reliable edge |
| breakdown 52w low | down | 3,186 | -0.09% | +0.02% | +0.18% | 50% | +0.1 | no reliable edge |
| death cross | down | 611 | -0.05% | -0.05% | -0.10% | 54% | -0.2 | no reliable edge |
| dark cloud cover | down | 1,055 | +0.26% | -0.22% | -0.39% | 56% | -0.5 | no reliable edge |
| hanging man | down | 6,039 | -0.35% | -0.24% | -0.10% | 56% | -3.2 | works as expected |
| three black crows | down | 183 | +0.31% | -0.32% | +0.30% | 51% | -0.7 | no reliable edge |

Past results do not guarantee future ones. Survivorship: stocks that were delisted are missing from the data, which flatters long-run returns a little.
