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

### In sample · September 2023 to April 2025

![In-sample equity and drawdown across three fee scenarios](charts/in-sample-equity.png)

![In-sample calendar-year returns and risk metrics](charts/in-sample-comparison.png)

![In-sample monthly net P&L heatmaps](charts/in-sample-monthly.png)

### Out of sample + holdout · May 2025 to December 2026

![Combined evaluation equity and drawdown across three fee scenarios](charts/combined-equity.png)

![Combined evaluation calendar-year returns and risk metrics](charts/combined-comparison.png)

![Combined evaluation monthly net P&L heatmaps](charts/combined-monthly.png)
