#!/usr/bin/env python3
"""Thin run entry point for Step 03 indicators."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step03_indicator.validate_indicators import run_step03_indicator


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Step 03: compute baseline, annual anomalies, and period-mean regional JJA warming."
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    args = parser.parse_args()

    result = run_step03_indicator(Path(args.root))
    print(f"Wrote: {result.baseline_path}")
    print(f"Wrote: {result.anomalies_path}")
    print(f"Wrote: {result.period_means_path}")
    print(f"Baseline rows: {result.baseline_rows}")
    print(f"Anomaly rows: {result.anomalies_rows}")
    print(f"Period-mean rows: {result.period_means_rows}")


if __name__ == "__main__":
    main()
