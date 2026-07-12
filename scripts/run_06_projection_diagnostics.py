#!/usr/bin/env python3
"""Thin run entry point for Step 06 projection diagnostics."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step06_projection_diagnostics.master_summary_table import (
    run_step06_projection_diagnostics,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Step 06: compute equal-model-weighted mixture prediction ranges, SNR "
            "diagnostics, threshold exceedance probabilities, and regional-temporal "
            "summary table."
        )
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    args = parser.parse_args()

    result = run_step06_projection_diagnostics(Path(args.root))
    print(f"Wrote: {result.prediction_ranges_path}")
    print(f"Wrote: {result.signal_to_noise_path}")
    print(f"Wrote: {result.threshold_exceedance_path}")
    print(f"Wrote: {result.master_summary_path}")
    print(f"Prediction range rows: {result.prediction_ranges_rows}")
    print(f"SNR rows: {result.signal_to_noise_rows}")
    print(f"Threshold rows: {result.threshold_exceedance_rows}")
    print(f"Summary rows: {result.master_summary_rows}")


if __name__ == "__main__":
    main()
