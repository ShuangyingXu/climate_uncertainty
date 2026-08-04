#!/usr/bin/env python3
"""Thin run entry point for Step 07 robustness diagnostics."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step07_robustness.compare_full_vs_balanced import run_step07_robustness


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Step 07: run hierarchical bootstrap confidence intervals and "
            "balanced 20-member sensitivity analysis."
        )
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    parser.add_argument(
        "--bootstrap-samples",
        type=int,
        default=1000,
        help="Number of hierarchical bootstrap resamples (default: 1000).",
    )
    parser.add_argument(
        "--balanced-repeats",
        type=int,
        default=100,
        help="Number of balanced 20-member repeats (default: 100).",
    )
    parser.add_argument(
        "--balanced-sample-size",
        type=int,
        default=20,
        help="Members sampled per model in balanced sensitivity (default: 20).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible Step 07 sampling.",
    )
    args = parser.parse_args()

    result = run_step07_robustness(
        Path(args.root),
        bootstrap_samples=args.bootstrap_samples,
        balanced_repeats=args.balanced_repeats,
        balanced_sample_size=args.balanced_sample_size,
        random_seed=args.seed,
    )
    print(f"Wrote: {result.bootstrap_output_path}")
    print(f"Wrote: {result.balanced_output_path}")
    print(f"Bootstrap CI rows: {result.bootstrap_rows}")
    print(f"Balanced sensitivity rows: {result.balanced_rows}")


if __name__ == "__main__":
    main()
