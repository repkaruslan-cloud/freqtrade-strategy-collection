# Results data dictionary

The three CSV files are copied from the supplied exports. No values are recalculated in this repository. All percentage fields are preserved as stored in the CSV.

## Columns

| Column | Description based on its name and contents |
|---|---|
| `strategy` | Strategy identifier recorded by the export. It is not guaranteed to match the Python class string in all three files. |
| `backtest_archive` | Name/path recorded for the source backtest archive. |
| `period` | Monthly period label in `YYYY-MM → YYYY-MM` form. |
| `timeframe` | Timeframe recorded in that CSV export. Compare with the corresponding strategy source; two datasets differ. |
| `start`, `end` | Backtest start/end timestamps, formatted in the supplied files as day/month/year and time. |
| `config_id` | Identifier recorded for the backtest configuration. |
| `initial_balance` | Starting balance value recorded in the export. All supplied rows show 1,000. |
| `compound_mode` | Compounding mode recorded in the export. All supplied rows show `percentage`. |
| `balance_start`, `balance_end` | Balance at the beginning and end of the period, as recorded in the export. |
| `period_profit` | Profit/loss amount recorded for that period. |
| `period_return_pct_on_balance` | Period return percentage relative to the period's starting balance, as named in the export. |
| `cumulative_profit`, `cumulative_return_pct` | Cumulative profit and cumulative return fields recorded in the export. |
| `year_cumulative_profit` | Annual cumulative profit field recorded in the export. Its exact reset/aggregation implementation is not included in this repository. |
| `avg_mae_pct`, `max_mae_pct` | Average and maximum MAE percentage fields. Blank values occur in periods with no trades. |
| `trades` | Number of trades recorded for the period. |
| `winrate_pct`, `avg_profit_pct` | Win-rate and average-profit percentages recorded in the export. |
| `total_profit_usdt`, `total_profit_pct` | Total profit amount and percentage recorded in the export. |
| `cagr_pct` | CAGR percentage field recorded in the export. |
| `sharpe`, `sortino`, `profit_factor` | Risk/return statistics recorded in the export. |
| `max_dd_usdt`, `max_dd_pct` | Maximum drawdown amount and percentage recorded in the export. |
| `trades_per_day` | Average trades-per-day field recorded in the export. |
| `market_change_pct` | Market-change percentage recorded in the export. |

## Dataset inventory

| CSV | Rows | Period range | CSV timeframe | Trades | Zero-trade rows | Blank MAE rows | Unique config IDs |
|---|---:|---|---:|---:|---:|---:|---:|
| `ElliotV8_original_ichiv3MPreal_compounded.csv` | 83 | 2020-01 to 2026-12 | 5m | 4,111 | 1 | 1 | 1 |
| `NotAnotherSMAOffsetStrategyMPreal_compounded.csv` | 64 | 2021-08 to 2026-12 | 3d | 532 | 2 | 2 | 1 |
| `SMAOffsetProtectOptV1MPreal_compounded.csv` | 83 | 2020-01 to 2026-12 | 30m | 956 | 3 | 3 | 1 |

The period end labels are exclusive month boundaries. For example, `2026-11 → 2026-12` denotes the November 2026 chunk ending at the December 2026 boundary; it is not a December 2026 monthly result.

## Caveats

- Empty MAE values coincide with rows that have zero trades in the supplied datasets. They should not be interpreted as zero adverse excursion.
- Compounded balances are path-dependent and can grow dramatically. The figures are historical backtest outputs, not forecasts.
- The CSVs do not contain enough information to independently reconstruct every statistic. The original calculation script, full config, trade exports and source archives were not included.
- Do not mix CSV timeframes with source timeframes without resolving the discrepancies documented in the root README.
