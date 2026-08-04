#!/usr/bin/env python3
"""Thin run entry point for Step 00 workflow checks."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from climate_uncertainty.utils.workflow_check import check_workflow_design, format_report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Step 00: validate workflow.md existence and required current-design terms."
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="Project root directory (defaults to current directory)",
    )
    args = parser.parse_args()

    result = check_workflow_design(Path(args.root).resolve())
    print(format_report(result))
    if not result.ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
