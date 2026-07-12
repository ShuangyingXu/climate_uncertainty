#!/usr/bin/env python3
"""Thin run entry point for Step 08 figure generation."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step08_figures import run_step08_figures


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Step 08: generate workflow-defined figures into main and appendix folders."
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    parser.add_argument(
        "--output-main-dir",
        default=None,
        help="Optional custom output directory for main figures.",
    )
    parser.add_argument(
        "--output-appendix-dir",
        default=None,
        help="Optional custom output directory for appendix figures.",
    )
    args = parser.parse_args()

    result = run_step08_figures(
        Path(args.root),
        output_main_dir=Path(args.output_main_dir).resolve() if args.output_main_dir else None,
        output_appendix_dir=(
            Path(args.output_appendix_dir).resolve() if args.output_appendix_dir else None
        ),
    )

    print(f"Main output dir: {result.output_main_dir}")
    print(f"Appendix output dir: {result.output_appendix_dir}")
    print("Generated Step 08 figure files:")
    for path in result.generated_files:
        print(f"- {path}")


if __name__ == "__main__":
    main()
