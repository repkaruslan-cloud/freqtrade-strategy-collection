#!/usr/bin/env python3
"""Validate packaged monthly compounded Freqtrade result CSVs.

Uses only the Python standard library. It checks file shape and highlights
known differences between strategy source metadata and result exports.
It does not recalculate or certify backtest performance.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "results" / "monthly_compounded"

REQUIRED_COLUMNS = {
    "strategy", "backtest_archive", "period", "timeframe", "start", "end",
    "config_id", "initial_balance", "compound_mode", "balance_start",
    "period_profit", "period_return_pct_on_balance", "balance_end",
    "cumulative_profit", "cumulative_return_pct", "year_cumulative_profit",
    "avg_mae_pct", "max_mae_pct", "trades", "winrate_pct", "avg_profit_pct",
    "total_profit_usdt", "total_profit_pct", "cagr_pct", "sharpe", "sortino",
    "profit_factor", "max_dd_usdt", "max_dd_pct", "trades_per_day",
    "market_change_pct",
}

EXPECTED = {
    "ElliotV8_original_ichiv3MPreal_compounded.csv": {
        "strategy": "ElliotV8_original_ichiv3MPreal",
        "timeframe": "5m",
    },
    "NotAnotherSMAOffsetStrategyMPreal_compounded.csv": {
        "strategy": "NotAnotherSMAOffsetStrategyMPreal",
        "timeframe": "3d",  # CSV metadata; source file currently says 5m.
    },
    "SMAOffsetProtectOptV1MPreal_compounded.csv": {
        "strategy": "SMAOffsetProtectOptV1",  # Alias recorded in supplied CSV.
        "timeframe": "30m",  # CSV metadata; source file currently says 5m.
    },
}


def validate_file(path: Path) -> list[str]:
    issues: list[str] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = sorted(REQUIRED_COLUMNS - columns)
        if missing:
            issues.append(f"ERROR: missing columns: {', '.join(missing)}")
            return issues

        rows = list(reader)

    if not rows:
        issues.append("ERROR: CSV contains no data rows")
        return issues

    periods = [row["period"] for row in rows]
    duplicate_periods = sorted({period for period in periods if periods.count(period) > 1})
    if duplicate_periods:
        issues.append(f"WARNING: duplicate period labels: {', '.join(duplicate_periods)}")

    expected = EXPECTED.get(path.name)
    if expected:
        strategy_values = sorted({row["strategy"] for row in rows})
        timeframe_values = sorted({row["timeframe"] for row in rows})
        if strategy_values != [expected["strategy"]]:
            issues.append(
                f"WARNING: strategy labels differ from documented CSV metadata: {strategy_values}"
            )
        if timeframe_values != [expected["timeframe"]]:
            issues.append(
                f"WARNING: timeframe values differ from documented CSV metadata: {timeframe_values}"
            )

    zero_trade_rows = sum(int(float(row["trades"] or 0)) == 0 for row in rows)
    blank_mae_rows = sum(not row["avg_mae_pct"].strip() for row in rows)
    if zero_trade_rows:
        issues.append(f"INFO: {zero_trade_rows} period(s) contain zero trades")
    if blank_mae_rows:
        issues.append(f"INFO: {blank_mae_rows} row(s) have blank average MAE")

    issues.append(f"OK: {len(rows)} rows, {len(columns)} columns")
    return issues


def main() -> int:
    failed = False
    for name in EXPECTED:
        path = RESULTS_DIR / name
        print(f"\n{name}")
        if not path.is_file():
            print("ERROR: file not found")
            failed = True
            continue
        messages = validate_file(path)
        for message in messages:
            print(f"  {message}")
            if message.startswith("ERROR:"):
                failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
