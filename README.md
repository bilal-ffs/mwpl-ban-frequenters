# Can Frequenting the MWPL F&O Ban Hide an Edge?

The project uses 15-minute NSE cash-equity OHLCV exports for the 18-stock MWPL basket. The split uses shared calendar dates in Asia/Kolkata for every stock. IREDA enters the dataset when its history starts.

| Partition | Inclusive dates | Purpose |
| --- | --- | --- |
| In sample | 1 September 2023 to 30 April 2025 | Develop and calibrate the strategy |
| Out of sample | 1 May 2025 to 28 February 2026 | Evaluate the frozen strategy |
| Holdout | 1 March 2026 onward | Reserve for final evaluation |

Run `python split_data.py` with the source CSVs in the project root. Python 3.10 or later is required. The script writes one OHLCV CSV per symbol in each subfolder of `data/`. Use an empty destination when regenerating a split. Original exports stay in place.

Git tracks only the project documentation and splitter. Keep proprietary entry logic in `private/`. Source exports, generated data, and local strategy files are ignored. Split files contain six OHLCV fields, including the timestamp. The original TradingView indicator and signal columns remain in the source exports.

Use the in-sample partition for parameter selection. Freeze the strategy and evaluation settings before opening the out-of-sample partition. Keep the holdout out of exploratory analysis, tuning, and routine backtest runs.
