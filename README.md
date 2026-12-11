# MWPL Ban Frequenters

A long-only equity backtest on 15-minute bars for 18 NSE stocks selected for ownership structures that may make them more prone to recurring market-wide position limit (MWPL) bans. The primary evaluation runs continuously from May 2025 through 9 December 2026, covering the out-of-sample and holdout windows.

## Out-of-sample + holdout results

At 10 bps per side, the strategy returned **+22.53% net**, with **8.96% maximum intraday drawdown**, **1.19 Sharpe**, and **2,491 closed trades**. At 15 bps per side, net return fell to **+6.86%** and drawdown rose to **12.31%**. BHEL, LAURUSLABS, and MCX accounted for **87.31%** of the period's net P&L.

## In-sample results

From September 2023 through April 2025, the strategy returned **+128.08% net** at 10 bps per side, with **6.55% maximum intraday drawdown**, **3.26 Sharpe**, and **2,353 closed trades**. This was the period used to select the amplitude.

[Benchmark](#nifty-500-benchmark) | [Performance](#performance) | [Robustness](#robustness) | [Data and project files](#data-and-project-files)

## Nifty 500 benchmark

The benchmark uses TradingView's daily Nifty 500 price-index closes (`NSE:CNX500`). Index returns exclude dividends. The strategy uses amplitude 5, next-open fills, and 10 bps per side. Both curves start at 100 on the first matched session close, so the first session's P&L is excluded from this comparison. Drawdown and Sharpe use daily closes.

| Period | Series | Net return | Daily-close max drawdown | Sharpe |
| --- | --- | ---: | ---: | ---: |
| In sample | Strategy | +128.08% | 6.34% | 3.26 |
| In sample | Nifty 500 price index | +29.02% | 18.84% | 1.12 |
| Out of sample + holdout | Strategy | +23.11% | 7.83% | 1.22 |
| Out of sample + holdout | Nifty 500 price index | +10.46% | 14.82% | 0.53 |

**Benchmark equity and drawdown.** The strategy finished ahead of the Nifty 500 price index in both periods, with a shallower daily-close drawdown.

![Strategy and Nifty 500 equity and drawdown in both periods](charts/nifty500-price-benchmark.png)

### Same-stock benchmark

The same 18 stocks gained **53.38%** in 2024 under buy-and-hold, versus **63.58%** for the strategy and **15.16%** for the Nifty 500 price index. The basket itself had a strong year. In out-of-sample plus holdout, the strategy finished **0.62 percentage points** ahead of the exposure-scaled passive comparison, with similar daily-close drawdown.

| Period | Series | Return | Daily-close max drawdown | Sharpe |
| --- | --- | ---: | ---: | ---: |
| 2024 | Strategy | +63.58% | 6.34% | 3.20 |
| 2024 | Same-stock buy-and-hold | +53.38% | 13.59% | 1.62 |
| 2024 | Exposure-scaled passive | +39.23% | 12.29% | 1.93 |
| Out of sample + holdout | Strategy | +22.53% | 7.83% | 1.19 |
| Out of sample + holdout | Same-stock buy-and-hold | +52.43% | 17.21% | 1.31 |
| Out of sample + holdout | Exposure-scaled passive | +21.91% | 7.87% | 1.16 |

**Equity and drawdown.** Compare the strategy with owning the same basket outright and with holding it at the strategy's prior-close invested fraction.

![Same-stock passive and exposure-scaled benchmarks against the strategy in 2024 and out of sample plus holdout](charts/same-stock-benchmark.png)

The passive basket starts with equal allocations, buys each stock at its first available open in the window with a 10 bps entry charge, and holds to the final close. Both series use the same exported price data, with no separately credited dividends. The strategy carries its 2023 positions into 2024. The exposure-scaled series multiplies each passive daily return by the strategy's previous closing exposure. It assumes zero cash yield and omits the extra trading costs of adjusting that exposure daily.

### What explains the strong 2024 result?

**The selected stocks had a standout year.** In 2024, the passive basket gained **53.38%** while the Nifty 500 price index gained **15.16%**. The strategy gained **63.58%**, and 2024 contributed about **59%** of total in-sample net P&L. The strategy beat exposure-scaled passive ownership by **24.35 percentage points** that year. That comparison comes from the same period used for parameter selection.

**The advantage narrowed in the later period.** Out of sample plus holdout, the return gap versus exposure-scaled passive fell to **0.62 percentage points**, and daily-close drawdown was nearly identical (**7.83% vs. 7.87%**). This comparison suggests that lower exposure explains much of the drawdown reduction relative to full buy-and-hold. The later results provide limited evidence that the trading rules added returns beyond that exposure difference. Ban frequency and its contribution to returns remain open research questions.

**Return and drawdown at comparable exposure.** The large 2024 gaps narrow sharply in out-of-sample plus holdout.

![Strategy and exposure-scaled passive return and drawdown in 2024 and out of sample plus holdout](charts/exposure-comparison.png)

### Regression alpha

Alpha is the intercept from a daily regression of strategy returns after 10 bps per side on one benchmark at a time, using a zero cash rate. Multiply the daily intercept by 252 to annualize it. The 95% confidence intervals use Newey–West standard errors with five session lags. Returns are aligned close to close. The 2024 window is part of the in-sample period used for parameter selection.

| Period | Benchmark | Daily beta | Annualized alpha | 95% confidence interval |
| --- | --- | ---: | ---: | ---: |
| In sample | Nifty 500 price index | 0.70 | +40.26% | +23.38% to +57.15% |
| In sample | Same-stock buy-and-hold | 0.42 | +29.66% | +17.72% to +41.60% |
| 2024 (in sample) | Nifty 500 price index | 0.73 | +40.05% | +18.11% to +61.98% |
| 2024 (in sample) | Same-stock buy-and-hold | 0.45 | +29.53% | +14.56% to +44.49% |
| Out of sample + holdout | Nifty 500 price index | 0.57 | +9.70% | −2.29% to +21.68% |
| Out of sample + holdout | Same-stock buy-and-hold | 0.42 | +1.34% | −7.01% to +9.69% |

**Later-period alpha was smaller against the same-stock benchmark, and both later-period intervals include zero.** This is consistent with the small advantage in the exposure-scaled comparison. The intervals do not account for parameter selection.

![Annualized regression alpha and 95% confidence intervals against both benchmarks](charts/benchmark-alpha.png)

## Performance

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

### Out of sample + holdout · May 2025 to December 2026

**Equity and drawdown.** At 15 bps per side, the portfolio gained 6.86% versus 22.53% at 10 bps, with deeper drawdowns.

![Combined evaluation equity and drawdown across three fee scenarios](charts/combined-equity.png)

**Annual returns and risk metrics.** Both years are partial. The 2026 return falls to roughly 0.4% at 15 bps per side.

![Combined evaluation calendar-year returns and risk metrics](charts/combined-comparison.png)

**Monthly net P&L.** Each cell shows the change in portfolio equity after fees, in thousands of rupees.

![Combined evaluation monthly net P&L heatmaps](charts/combined-monthly.png)

**Monthly net returns.** Each cell expresses the monthly gain or loss as a percentage of equity at the start of the month.

![Combined evaluation monthly percentage-return heatmaps](charts/combined-monthly-returns.png)

**Trade and stock diagnostics.** At 10 bps per side, median closed-trade holding time was 25.75 hours and 11 of 18 stocks finished positive.

![Combined evaluation trade P&L, holding duration, and stock-level returns](charts/combined-diagnostics.png)

### In sample · September 2023 to April 2025

**Equity and drawdown.** The portfolio gained 128.08% at 10 bps per side and 101.10% at 15 bps.

![In-sample equity and drawdown across three fee scenarios](charts/in-sample-equity.png)

**Annual returns and risk metrics.** The bars compare fee scenarios by calendar year and show the impact on CAGR, Sharpe, Sortino, Calmar, drawdown, and profit factor. The first and last years are partial.

![In-sample calendar-year returns and risk metrics](charts/in-sample-comparison.png)

**Monthly net P&L.** The rupee heatmap shows each month's contribution to portfolio equity after fees.

![In-sample monthly net P&L heatmaps](charts/in-sample-monthly.png)

**Monthly net returns.** Returns are scaled by starting monthly equity to compare months as the portfolio grows.

![In-sample monthly percentage-return heatmaps](charts/in-sample-monthly-returns.png)

**Parameter sensitivity.** The in-sample sweep compares amplitudes 1–5 across all three fee levels. Amplitude 5 was carried forward.

![In-sample sensitivity to amplitude and fees](charts/in-sample-sensitivity.png)

**Trade and stock diagnostics.** At 10 bps per side, median closed-trade holding time was 28.5 hours and all 18 stocks finished positive.

![In-sample trade P&L, holding duration, and stock-level returns](charts/in-sample-diagnostics.png)

## Robustness

### Attribution and robustness

These tests use amplitude 5 and 10 bps per side. Attribution expresses each stock's net P&L as percentage points of the starting portfolio. Leave-one-out Sharpe recalculates daily portfolio returns after removing one stock and its starting capital.

The sequence test generates 2,000 day orderings per period and applies each ordering to all stock sleeves together. Each permutation preserves the returns observed together on a day and each sleeve's compounded terminal return. Shuffling breaks chronological dependence, so the resulting session-close drawdowns measure sensitivity to return order. The drawdown figures in the main metrics table use intraday observations.

| Period | Top three share of net P&L | Full Sharpe | Leave-one-out Sharpe range | Observed session-close drawdown | Shuffled drawdown median / 95th percentile |
| --- | ---: | ---: | ---: | ---: | ---: |
| In sample | 48.84% | 3.26 | 2.90–3.35 | 6.34% | 8.51% / 12.90% |
| Out of sample + holdout | 87.31% | 1.19 | 0.90–1.32 | 7.83% | 8.96% / 13.75% |

BHEL, LAURUSLABS, and MCX generated 19.67 percentage points of the combined period's 22.53% net return. Excluding LAURUSLABS produced the lowest combined Sharpe, and excluding IEX produced the highest.

**In-sample attribution and robustness.** Leave-one-out Sharpe ranged from 2.90 to 3.35. The observed drawdown was lower than the shuffled median.

![In-sample attribution, leave-one-out Sharpe, and return-order drawdown](charts/in-sample-robustness.png)

**Combined-period attribution and robustness.** The top three stocks drove 87.31% of net P&L, and Sharpe stayed positive after every single-stock exclusion.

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

## Methodology and limitations

The basket selection considered government lock-ups, market infrastructure institution (MII) ownership caps, and concentrated private holdings. The hypothesis is that these ownership structures can constrain tradable float and cause a given level of derivatives exposure to use more of a stock's MWPL. Ban entry depends on market-wide futures-equivalent open interest exceeding 95% of the applicable limit. This backtest measures strategy performance on the selected basket. Historical ban frequency and its contribution to returns remain untested. [NSE Clearing position limits](https://www.nseclearing.in/risk-management/equity-derivatives/position-limits)

- **Execution.** The baseline uses amplitude 5. Signals use completed bars and fill at the next available bar's open. The simulator starts with INR 18 lakh, allocates INR 1 lakh per stock, and compounds within each stock using fractional sizing. Open positions are marked at the final close.
- **Costs.** The 10 bps baseline allowance applies to each entry and exit, with 12 and 15 bps as stress scenarios. Fees use executed notional. The model does not simulate market impact, liquidity limits, or partial fills.
- **Evaluation.** Amplitude 5 was selected in sample. Amplitudes 3 and 4 were also examined on the out-of-sample window after selection. The holdout has since been evaluated, and the combined results reuse both periods. The basket is fixed, so the results apply to those 18 names.
- **Risk metrics.** Sharpe and Sortino use daily net returns, a zero benchmark, and 252 sessions per year. Calmar divides calendar-time CAGR by maximum intraday drawdown. Benchmark and sequence-test drawdowns use session closes.
- **Charts.** Equity curves use session-close marks. The main drawdown panels show each session's deepest intraday drawdown. Monthly P&L is the change in marked equity after fees. Holding duration includes overnight and weekend hours.

## Data and project files

The source files are 15-minute NSE cash-equity OHLCV exports from TradingView. Split dates use Asia/Kolkata time across the basket. IREDA enters the dataset when its history begins.

| Partition | Inclusive dates | Purpose |
| --- | --- | --- |
| In sample | 1 September 2023 to 30 April 2025 | Develop and calibrate the strategy |
| Out of sample | 1 May 2025 to 28 February 2026 | Evaluate the frozen strategy |
| Holdout | 1 March to 9 December 2026 | Final evaluation |

Run `python split_data.py` from the project root with the source CSVs in place and no existing `data/` directory. The tracked [splitter](split_data.py) requires Python 3.10 or later and writes one OHLCV CSV per stock per partition.

The repository tracks the splitter, this report, the chart PNGs, and CI checks. The local backtest and reporting scripts live under the Git-ignored `private/` directory. Source exports and generated datasets are also ignored. The tracked splitter reproduces the data partitions. Reproducing the strategy results requires the private runner and source data.

GitHub Actions runs the public checks on pushes and pull requests to `main`. Run the same checks locally with `python -m unittest discover -s tests -v`. The splitter tests use synthetic bars, and the README check verifies every embedded chart.
