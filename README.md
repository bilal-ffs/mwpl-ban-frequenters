# NSE Equity Strategy Research

The project uses 15-minute NSE cash-equity OHLCV exports for the 18-stock MWPL basket. The split uses shared calendar dates in Asia/Kolkata for every stock. IREDA enters the dataset when its history starts.

| Partition | Inclusive dates | Purpose |
| --- | --- | --- |
| In sample | 1 September 2023 to 30 April 2025 | Develop and calibrate the strategy |
| Out of sample | 1 May 2025 to 28 February 2026 | Evaluate the frozen strategy |
| Holdout | 1 March 2026 onward | Reserve for final evaluation |

Run `python split_data.py` with the source CSVs in the project root. Python 3.10 or later is required. The script writes one OHLCV CSV per symbol in each subfolder of `data/`. Use an empty destination when regenerating a split. Original exports stay in place.

Git tracks the project documentation, splitter, and report images. Keep proprietary entry logic in `private/`. Source exports, split data, and local strategy files are ignored. Split files contain six fields, including the timestamp.

## Backtest results

The figures use amplitude 5 across all 18 stocks with a starting allocation of ₹18 lakh per period. Each scenario charges 10, 12, or 15 bps on entry and again on exit. Equity curves show session-close values, and the drawdown panels show each session's deepest intraday drawdown. Monthly P&L is the change in marked portfolio equity after fees.

Sharpe and Sortino use daily net portfolio returns, a zero risk-free rate and minimum acceptable return, and 252 sessions per year. Calmar divides calendar-time CAGR by maximum intraday drawdown. The combined run starts flat, uses in-sample bars for signal warmup, and carries positions across the March 2026 boundary. The holdout has been evaluated.

### Metrics by period

| Period | Cost per side | Net return | CAGR | Max drawdown | Sharpe | Sortino | Calmar | Profit factor | Closed trades |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| In sample | 10 bps | +128.08% | 64.21% | 6.55% | 3.26 | 5.52 | 9.81 | 1.62 | 2,353 |
| In sample | 12 bps | +116.88% | 59.30% | 6.55% | 3.06 | 5.13 | 9.05 | 1.57 | 2,353 |
| In sample | 15 bps | +101.10% | 52.23% | 6.56% | 2.76 | 4.56 | 7.96 | 1.49 | 2,353 |
| Out of sample | 10 bps | +10.93% | 13.40% | 8.29% | 1.20 | 1.98 | 1.62 | 1.17 | 1,286 |
| Out of sample | 12 bps | +7.80% | 9.53% | 8.87% | 0.88 | 1.43 | 1.07 | 1.12 | 1,286 |
| Out of sample | 15 bps | +3.26% | 3.97% | 9.73% | 0.41 | 0.64 | 0.41 | 1.05 | 1,286 |
| Holdout | 10 bps | +9.46% | 12.41% | 6.38% | 1.07 | 1.78 | 1.94 | 1.15 | 1,197 |
| Holdout | 12 bps | +6.63% | 8.67% | 6.64% | 0.78 | 1.26 | 1.30 | 1.11 | 1,197 |
| Holdout | 15 bps | +2.53% | 3.28% | 8.21% | 0.34 | 0.53 | 0.40 | 1.04 | 1,197 |
| Out of sample + holdout | 10 bps | +22.53% | 13.50% | 8.96% | 1.19 | 1.96 | 1.51 | 1.17 | 2,491 |
| Out of sample + holdout | 12 bps | +16.01% | 9.69% | 9.56% | 0.88 | 1.43 | 1.01 | 1.12 | 2,491 |
| Out of sample + holdout | 15 bps | +6.86% | 4.22% | 12.31% | 0.42 | 0.67 | 0.34 | 1.05 | 2,491 |
| Overall (all data) | 10 bps | +184.70% | 37.68% | 10.91% | 2.37 | 4.03 | 3.45 | 1.37 | 4,844 |
| Overall (all data) | 12 bps | +156.21% | 33.31% | 11.49% | 2.13 | 3.59 | 2.90 | 1.32 | 4,844 |
| Overall (all data) | 15 bps | +118.74% | 27.02% | 12.37% | 1.78 | 2.94 | 2.19 | 1.26 | 4,844 |

The standalone out-of-sample and holdout runs start flat with fresh capital and use earlier bars for signal warmup. The combined and overall runs carry capital and positions across their internal boundaries. Overall spans September 2023 through December 2026.

### In sample · September 2023 to April 2025

![In-sample equity and drawdown across three fee scenarios](charts/in-sample-equity.png)

![In-sample calendar-year returns and risk metrics](charts/in-sample-comparison.png)

![In-sample monthly net P&L heatmaps](charts/in-sample-monthly.png)

![In-sample monthly percentage-return heatmaps](charts/in-sample-monthly-returns.png)

The in-sample sensitivity test varies amplitude from 1 to 5 at each fee level. The later-period charts use the selected amplitude of 5.

![In-sample sensitivity to amplitude and fees](charts/in-sample-sensitivity.png)

![In-sample trade P&L, holding duration, and stock-level returns](charts/in-sample-diagnostics.png)

### Out of sample + holdout · May 2025 to December 2026

![Combined evaluation equity and drawdown across three fee scenarios](charts/combined-equity.png)

![Combined evaluation calendar-year returns and risk metrics](charts/combined-comparison.png)

![Combined evaluation monthly net P&L heatmaps](charts/combined-monthly.png)

![Combined evaluation monthly percentage-return heatmaps](charts/combined-monthly-returns.png)

Trade diagnostics use 10 bps per side. The P&L and holding-duration distributions use closed trades, and duration includes overnight and weekend hours. Stock returns include any open positions marked at the final close.

![Combined evaluation trade P&L, holding duration, and stock-level returns](charts/combined-diagnostics.png)

### Attribution and robustness

These tests use amplitude 5 and 10 bps per side. Attribution expresses each stock's net P&L as percentage points of the starting portfolio. Leave-one-out Sharpe recalculates daily portfolio returns after removing one stock and its starting capital.

The sequence test generates 2,000 day orderings per period and applies each ordering to all stock sleeves together. Each permutation preserves the returns observed together on a day and each sleeve's compounded terminal return. Shuffling breaks chronological dependence, so the resulting session-close drawdowns measure sensitivity to return order. The drawdown figures in the main metrics table use intraday observations.

| Period | Top three share of net P&L | Full Sharpe | Leave-one-out Sharpe range | Observed session-close drawdown | Shuffled drawdown median / 95th percentile |
| --- | ---: | ---: | ---: | ---: | ---: |
| In sample | 48.84% | 3.26 | 2.90–3.35 | 6.34% | 8.51% / 12.90% |
| Out of sample + holdout | 87.31% | 1.19 | 0.90–1.32 | 7.83% | 8.96% / 13.75% |

BHEL, LAURUSLABS, and MCX generated 19.67 percentage points of the combined period's 22.53% net return. Excluding LAURUSLABS produced the lowest combined Sharpe, and excluding IEX produced the highest.

![In-sample attribution, leave-one-out Sharpe, and return-order drawdown](charts/in-sample-robustness.png)

![Combined evaluation attribution, leave-one-out Sharpe, and return-order drawdown](charts/combined-robustness.png)

### Execution delay stress

This test keeps amplitude 5 and the existing 10 bps allowance per side. Baseline orders fill at the next bar's open. Delayed entry and exit orders fill at the second available bar's open after the signal, which can cross a session boundary.

| Period | Fill after signal | Net return | Max drawdown | Sharpe | Profit factor | Closed trades |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| In sample | Next open | +128.08% | 6.55% | 3.26 | 1.62 | 2,353 |
| In sample | Second open | +141.71% | 6.86% | 3.50 | 1.70 | 2,353 |
| Out of sample + holdout | Next open | +22.53% | 8.96% | 1.19 | 1.17 | 2,491 |
| Out of sample + holdout | Second open | +23.62% | 9.33% | 1.25 | 1.17 | 2,490 |

The delay improved historical net returns in both periods and increased maximum drawdown in both. Next-open execution remains the baseline.

### Nifty 500 benchmark

The benchmark uses TradingView's daily Nifty 500 price-index closes (`NSE:CNX500`). Index returns exclude dividends. The strategy uses amplitude 5, next-open fills, and 10 bps per side. Both curves start at 100 on the first matched session close, so the first session's P&L is excluded from this comparison. Drawdown and Sharpe use daily closes.

| Period | Series | Net return | Daily-close max drawdown | Sharpe |
| --- | --- | ---: | ---: | ---: |
| In sample | Strategy | +128.08% | 6.34% | 3.26 |
| In sample | Nifty 500 price index | +29.02% | 18.84% | 1.12 |
| Out of sample + holdout | Strategy | +23.11% | 7.83% | 1.22 |
| Out of sample + holdout | Nifty 500 price index | +10.46% | 14.82% | 0.53 |

![Strategy versus Nifty 500 price index, separately for both evaluation periods](charts/nifty500-price-benchmark.png)
