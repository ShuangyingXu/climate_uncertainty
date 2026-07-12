#!/usr/bin/env python3
"""Thin run entry point for Step 02 preprocessing."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step02_preprocessing.compute_annual_jja import run_step02_preprocessing


def main() -> None:
    parser = argparse.ArgumentParser(description="Step 02: preprocessing to annual regional JJA temperature.")
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    args = parser.parse_args()

    result = run_step02_preprocessing(Path(args.root))
    print(f"Wrote: {result.output_path}")
    print(f"Manifest tas files processed: {result.file_count}")
    print(f"Rows written: {result.row_count}")


if __name__ == "__main__":
    main()
