from __future__ import annotations

import argparse
import logging
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render report.qmd to PDF and DOCX")
    parser.add_argument("--input", default="report/report.qmd")
    parser.add_argument("--output-dir", default="report")
    parser.add_argument("--log-output", default="tables/report_render_log.csv")
    return parser.parse_args()


def render_format(input_path: Path, output_dir: Path, fmt: str) -> None:
    cmd = [
        "quarto",
        "render",
        str(input_path),
        "--to",
        fmt,
        "--output-dir",
        str(output_dir),
    ]
    subprocess.run(cmd, check=True)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output_dir)
    log_output_path = Path(args.log_output)
    render_rows: list[dict[str, str]] = []

    if not input_path.exists():
        raise FileNotFoundError(f"Report file not found: {input_path}")

    for fmt in ("pdf", "docx"):
        try:
            render_format(input_path, output_dir, fmt)
            logging.info("Rendered %s output", fmt)
            render_rows.append(
                {
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "format": fmt,
                    "status": "ok",
                    "output_path": str((output_dir / f"report.{fmt}").as_posix()),
                    "message": "Render completed",
                }
            )
        except FileNotFoundError:
            logging.error("Quarto is not available on PATH. Skipping report rendering.")
            render_rows.append(
                {
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "format": fmt,
                    "status": "missing_quarto",
                    "output_path": "",
                    "message": "Quarto executable was not found on PATH",
                }
            )
            break
        except subprocess.CalledProcessError as exc:
            logging.error("Render failed for %s with code %s", fmt, exc.returncode)
            render_rows.append(
                {
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "format": fmt,
                    "status": "render_failed",
                    "output_path": str((output_dir / f"report.{fmt}").as_posix()),
                    "message": f"Render exited with code {exc.returncode}",
                }
            )
            break

    log_output_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(render_rows, columns=["timestamp_utc", "format", "status", "output_path", "message"]).to_csv(
        log_output_path,
        index=False,
    )
    logging.info("Wrote report render log to %s", log_output_path)


if __name__ == "__main__":
    main()
