# Freqtrade Strategy Collection

A research repository containing three Freqtrade strategy implementations and their supplied monthly compounded backtest exports.

> **Research use only.** These strategies and historical backtest exports are not investment advice, a profitability guarantee, or a recommendation to run live funds. Backtest performance can be affected by market-data quality, fees, slippage, leverage, configuration, execution assumptions, and overfitting.

## Repository contents

```text
freqtrade-strategy-collection/
├── strategies/                  # Strategy source files, preserved as supplied
├── results/
│   └── monthly_compounded/       # Compounded monthly CSV exports
├── docs/                         # Strategy notes, data dictionary, reproducibility
├── tools/                        # CSV validation utility
└── .github/workflows/            # Basic automated quality checks
```

## Strategies

| Strategy class | Source file | Timeframe in source | Notes |
|---|---|---:|---|
| `ElliotV8_original_ichiv3MPreal` | [`ElliotV8_original_ichiv3MPreal.py`](strategies/ElliotV8_original_ichiv3MPreal.py) | `5m` | EWO/EMA-offset entries, RSI filters, HMA/SMA/EMA exit logic, trailing stop, custom leverage capped at 2x. |
| `NotAnotherSMAOffsetStrategyMPreal` | [`NotAnotherSMAOffsetStrategyMPreal.py`](strategies/NotAnotherSMAOffsetStrategyMPreal.py) | `5m` | EMA offsets, EWO and RSI entry conditions, entry-price confirmation, trailing stop. |
| `SMAOffsetProtectOptV1MPreal` | [`SMAOffsetProtectOptV1MPreal.py`](strategies/SMAOffsetProtectOptV1MPreal.py) | `5m` | EMA-offset entries/exits, EWO/RSI filters, optional protections disabled by default, custom leverage capped at 2x. |

The strategy files are copied without changing their trading logic. Review [`docs/strategy-notes.md`](docs/strategy-notes.md) for a more detailed source-based summary.

## Backtest result exports

The `results/monthly_compounded/` directory contains the three CSV files supplied with this package. Their filenames use the corrected spelling `compounded`; the CSV data itself is unchanged.

| Strategy dataset | Monthly rows | Period labels | Timeframe recorded in CSV | Trades recorded | Initial balance field | Config IDs |
|---|---:|---|---:|---:|---:|---:|
| Elliot V8 | 83 | `2020-01 → 2020-02` through `2026-11 → 2026-12` | `5m` | 4,111 | 1,000 | 1 |
| NotAnother SMA Offset | 64 | `2021-08 → 2021-09` through `2026-11 → 2026-12` | `3d` | 532 | 1,000 | 1 |
| SMA Offset Protect Opt | 83 | `2020-01 → 2020-02` through `2026-11 → 2026-12` | `30m` | 956 | 1,000 | 1 |

All three exports indicate `compound_mode=percentage`. The CSVs include monthly balance progression, period and cumulative returns, trade statistics, MAE fields, drawdown statistics, and market-change fields. Definitions and caveats are in [`docs/results-data-dictionary.md`](docs/results-data-dictionary.md).

### Important source/result alignment checks

The source strategies and CSV exports do **not** align perfectly on all metadata:

- `ElliotV8_original_ichiv3MPreal`: source timeframe `5m`; CSV timeframe `5m`; strategy name matches.
- `NotAnotherSMAOffsetStrategyMPreal`: source timeframe `5m`; CSV timeframe `3d`.
- `SMAOffsetProtectOptV1MPreal`: source timeframe `5m`; CSV timeframe `30m`; the CSV's `strategy` field is `SMAOffsetProtectOptV1`, while the Python class is `SMAOffsetProtectOptV1MPreal`.

These discrepancies are intentionally documented rather than silently reconciled. The CSV exports may have been generated using different strategy snapshots, configuration overrides, or timeframe settings. 

## Quick start

### Requirements

- A working Freqtrade installation (Docker is supported).
- The compatible Python environment and strategy dependencies used by that Freqtrade installation, including TA-Lib and `technical` where required by the strategy code.
- Historical candle data and a Freqtrade configuration appropriate to the intended exchange, trading mode, pairs, timeframe, and timerange.

The repository does not include exchange credentials, user configuration files, historical market data, or the original backtest ZIP archives.

### Use the strategies

Copy the desired files from `strategies/` into the `user_data/strategies/` directory of your Freqtrade installation. Then run a backtest using the **Python class name** as the strategy name, not the `.py` filename:

```bash
freqtrade backtesting \
  --strategy ElliotV8_original_ichiv3MPreal \
  --strategy-path user_data/strategies \
  --config user_data/config.json \
  --timerange 20240101-20240201
```

For a Docker Compose installation, run the same Freqtrade arguments through your configured service, for example:

```bash
docker compose run --rm <freqtrade-service> backtesting \
  --strategy ElliotV8_original_ichiv3MPreal \
  --strategy-path /freqtrade/user_data/strategies \
  --config /freqtrade/user_data/config.json \
  --timerange 20240101-20240201
```

Replace `<freqtrade-service>` and in-container paths with the values from your own Compose file. The one-month timerange above is an example only; it does not recreate the supplied CSV results by itself.

## Validate the packaged files

The CSV validator uses only the Python standard library:

```bash
python tools/validate_results.py
```

It checks required columns, row counts, duplicate period labels, and highlights the known source-versus-export timeframe/name differences. The strategy files are also syntax-checked in CI; syntax checking does not prove that a strategy will load or backtest successfully in a particular Freqtrade version.

## Research and reproducibility

- Strategy source is preserved as received; no indicators, parameters, entry rules, exit rules, or risk settings have been intentionally changed.
- Result CSV values are preserved; this repository does not recalculate or independently audit the reported returns.
- Compounding can produce very large hypothetical balances. Such results are sensitive to assumptions and should be independently reviewed before drawing conclusions.
- Some periods contain no trades, and MAE fields are blank for those periods. See the data notes.
- No full Freqtrade configuration, exact dependency lockfile, market-data bundle, or source backtest archives were supplied, so exact replay is not guaranteed.

## Attribution and licensing

The source comments include upstream attribution references (including `Rallipanos` and `IcHiAT`). Those comments have been retained.




