#!/usr/bin/env python3
"""Thin run entry point for Step 01 inventory."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step01_inventory.make_data_manifest import run_inventory_step


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Step 01: scan raw NetCDF files and write metadata inventory/manifest outputs."
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root (default: current dir)")
    parser.add_argument(
        "--allow-validation-errors",
        action="store_true",
        help="Write outputs even when validation finds mismatches and return success.",
    )
    args = parser.parse_args()

    strict = not args.allow_validation_errors
    result = run_inventory_step(Path(args.root), strict=strict)

    print(f"Wrote: {result.raw_inventory_path}")
    print(f"Wrote: {result.manifest_path}")
    if result.unmatched_path is not None:
        print(f"Wrote: {result.unmatched_path}")
    print(f"Parsed files: {result.parsed_count}")
    print(f"Unmatched files: {result.unmatched_count}")
    if result.errors:
        print("Validation issues:")
        for issue in result.errors:
            print(f"- {issue}")


if __name__ == "__main__":
    main()
