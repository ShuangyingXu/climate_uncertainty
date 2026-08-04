#!/usr/bin/env python3
"""Thin run entry point for Step 04 forced response."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step04_forced_response.export_forced_response import run_step04_forced_response


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Step 04: compute model-specific forced response and equal-weight multimodel mean."
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    args = parser.parse_args()

    result = run_step04_forced_response(Path(args.root))
    print(f"Wrote: {result.output_path}")
    print(f"Rows written: {result.row_count}")
    print(f"Models included (M): {result.model_count}")


if __name__ == "__main__":
    main()
