#!/usr/bin/env python3
"""Thin run entry point for Step 09 report generation."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.step09_report import run_step09_report


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Step 09: build seminar_report.md, seminar_report.qmd, and "
            "appendix_tables.xlsx, plus report/output table CSVs, from generated tables "
            "and figures."
        )
    )
    parser.add_argument("root", nargs="?", default=".", help="Project root directory")
    parser.add_argument(
        "--markdown-output",
        default=None,
        help="Optional custom output path for seminar_report.md.",
    )
    parser.add_argument(
        "--quarto-output",
        default=None,
        help="Optional custom output path for seminar_report.qmd.",
    )
    parser.add_argument(
        "--references-output",
        default=None,
        help="Optional custom output path for references.bib.",
    )
    parser.add_argument(
        "--appendix-output",
        default=None,
        help="Optional custom output path for appendix_tables.xlsx.",
    )
    parser.add_argument(
        "--report-output-dir",
        default=None,
        help="Optional custom output directory for report table CSV files.",
    )
    args = parser.parse_args()

    result = run_step09_report(
        Path(args.root),
        markdown_output_path=Path(args.markdown_output).resolve() if args.markdown_output else None,
        quarto_output_path=Path(args.quarto_output).resolve() if args.quarto_output else None,
        references_output_path=(
            Path(args.references_output).resolve() if args.references_output else None
        ),
        appendix_tables_output_path=(
            Path(args.appendix_output).resolve() if args.appendix_output else None
        ),
        report_output_dir=(
            Path(args.report_output_dir).resolve() if args.report_output_dir else None
        ),
    )

    print(f"Wrote: {result.markdown_path}")
    print(f"Wrote: {result.quarto_path}")
    print(f"Wrote: {result.references_path}")
    print(f"Wrote: {result.appendix_tables_path}")
    print(f"Wrote report table CSVs: {result.report_output_dir}")
    print(f"Report table CSV count: {result.report_table_csv_count}")
    print(f"Summary rows: {result.summary_rows}")
    print(f"Threshold rows: {result.threshold_rows}")
    print(f"Figure count: {result.figure_count}")


if __name__ == "__main__":
    main()
