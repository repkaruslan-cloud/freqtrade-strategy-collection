# Reproducibility and limitations

## What is included

- Three strategy source files.
- Three monthly compounded-result CSV exports.
- A validator for the CSV structure and known metadata differences.

## What is not included

- The exact Freqtrade version used for each original result.
- The complete JSON/YAML backtest configurations.
- Historical OHLCV data and exchange metadata.
- The source `.zip` archives referenced in the CSV `backtest_archive` column.
- The original script that generated the compounded CSVs and every derived field.
- A dependency lockfile or a tested container image.

## Metadata discrepancies to resolve before claiming a replay

| Dataset | Source class | Source timeframe | CSV `strategy` field | CSV timeframe |
|---|---|---:|---|---:|
| Elliot V8 | `ElliotV8_original_ichiv3MPreal` | 5m | `ElliotV8_original_ichiv3MPreal` | 5m |
| NotAnother SMA Offset | `NotAnotherSMAOffsetStrategyMPreal` | 5m | `NotAnotherSMAOffsetStrategyMPreal` | 3d |
| SMA Offset Protect Opt | `SMAOffsetProtectOptV1MPreal` | 5m | `SMAOffsetProtectOptV1` | 30m |

Possible explanations include a config-level timeframe override or a different source revision, but the supplied files do not establish which explanation is correct. 


