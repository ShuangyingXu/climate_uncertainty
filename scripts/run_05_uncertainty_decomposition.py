#!/usr/bin/env python3
"""Thin run entry point for Step 05 uncertainty decomposition."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step05_uncertainty_decomposition.export_decomposition import (
    run_step05_uncertainty_decomposition,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Step 05: compute internal variability, model uncertainty, total uncertainty, "
            "and contribution rates."
        )
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    args = parser.parse_args()

    result = run_step05_uncertainty_decomposition(Path(args.root))
    print(f"Wrote: {result.internal_variability_path}")
    print(f"Wrote: {result.model_uncertainty_path}")
    print(f"Wrote: {result.uncertainty_decomposition_path}")
    print(f"Wrote: {result.contribution_percent_path}")
    print(f"Internal rows: {result.internal_rows}")
    print(f"Model rows: {result.model_rows}")
    print(f"Decomposition rows: {result.decomposition_rows}")
    print(f"Contribution rows: {result.contribution_rows}")


if __name__ == "__main__":
    main()
