from __future__ import annotations

import argparse
import csv
import logging
import re
from pathlib import Path


SCENARIO_PATTERN = re.compile(r"^(ssp\d{3}|rcp\d{2,3}|historical|hist)$", re.IGNORECASE)
MEMBER_PATTERN = re.compile(r"^(r\d+i\d+p\d+f\d+|\d+\.\d+i\d+p\d+f\d+)$", re.IGNORECASE)
DATE_RANGE_PATTERN_6 = re.compile(r"^(\d{6})-(\d{6})$")
DATE_RANGE_PATTERN_4 = re.compile(r"^(\d{4})-(\d{4})$")

NON_MODEL_TOKENS = {"cmip6", "historical", "hist"}
MODEL_ALIASES = {
    "E3SMV2": "E3SMv2",
    "MPI-GE": "MPI-GE CMIP6",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build manifest from raw MMLEAv2 NetCDF files")
    parser.add_argument("--raw-dir", default="data/raw", help="Directory containing raw NetCDF files")
    parser.add_argument(
        "--output",
        default="metadata/data_manifest.csv",
        help="Output CSV path for the file manifest",
    )
    parser.add_argument(
        "--unmatched-output",
        default="metadata/unmatched_files.csv",
        help="CSV path for NetCDF files that could not be parsed conservatively",
    )
    return parser.parse_args()


def validate_year(year: int) -> bool:
    return 1800 <= year <= 2300


def parse_year_bounds(token: str) -> tuple[str, str] | None:
    match_6 = DATE_RANGE_PATTERN_6.fullmatch(token)
    if match_6:
        start_raw, end_raw = match_6.groups()
        start_year, end_year = int(start_raw[:4]), int(end_raw[:4])
        start_month, end_month = int(start_raw[4:]), int(end_raw[4:])
        if not (1 <= start_month <= 12 and 1 <= end_month <= 12):
            return None
        if not (validate_year(start_year) and validate_year(end_year)):
            return None
        if start_year > end_year:
            return None
        return str(start_year), str(end_year)

    match_4 = DATE_RANGE_PATTERN_4.fullmatch(token)
    if match_4:
        start_year, end_year = int(match_4.group(1)), int(match_4.group(2))
        if not (validate_year(start_year) and validate_year(end_year)):
            return None
        if start_year > end_year:
            return None
        return str(start_year), str(end_year)

    return None


def parse_scenario(tokens: list[str]) -> tuple[str, int] | None:
    ssp_or_rcp: list[tuple[str, int]] = []
    generic: list[tuple[str, int]] = []

    for idx, token in enumerate(tokens):
        if not SCENARIO_PATTERN.fullmatch(token):
            continue
        token_lower = token.lower()
        if token_lower.startswith("ssp") or token_lower.startswith("rcp"):
            ssp_or_rcp.append((token, idx))
        else:
            generic.append((token, idx))

    if ssp_or_rcp:
        scenario, idx = ssp_or_rcp[0]
        return scenario.upper(), idx
    if len(generic) == 1:
        scenario, idx = generic[0]
        return scenario.upper(), idx
    return None


def parse_member(tokens: list[str]) -> tuple[str, int] | None:
    matches = [(token, idx) for idx, token in enumerate(tokens) if MEMBER_PATTERN.fullmatch(token)]
    if len(matches) != 1:
        return None
    return matches[0]


def parse_model(tokens: list[str], upper_tokens: list[str], stop_idx: int) -> str | None:
    if stop_idx <= 2:
        return None

    candidate_tokens = tokens[2:stop_idx]
    cleaned = [tok for tok in candidate_tokens if tok.lower() not in NON_MODEL_TOKENS]
    if not cleaned:
        return None

    if len(cleaned) > 2:
        # Too ambiguous to parse conservatively.
        return None

    model_raw = " ".join(cleaned)
    if model_raw.upper() == "MPI-GE" and "CMIP6" in upper_tokens:
        return "MPI-GE CMIP6"

    return MODEL_ALIASES.get(model_raw.upper(), model_raw)


def parse_metadata_from_filename(path: Path) -> tuple[dict[str, str] | None, str]:
    if path.suffix.lower() != ".nc":
        return None, "Not a NetCDF file"

    stem = path.stem
    tokens = stem.split("_")
    upper_tokens = [tok.upper() for tok in tokens]

    if len(tokens) < 5:
        return None, "Too few underscore-delimited tokens"

    variable = tokens[0].strip()
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", variable):
        return None, "Invalid variable token"

    year_bounds = parse_year_bounds(tokens[-1])
    if year_bounds is None:
        return None, "Could not parse trailing year range"
    start_year, end_year = year_bounds

    scenario_info = parse_scenario(tokens)
    if scenario_info is None:
        return None, "Could not parse scenario token"
    scenario, scenario_idx = scenario_info

    member_info = parse_member(tokens)
    if member_info is None:
        return None, "Could not parse member token"
    member, member_idx = member_info

    stop_idx = min(scenario_idx, member_idx)
    model = parse_model(tokens, upper_tokens, stop_idx)
    if not model:
        return None, "Could not parse model token(s) conservatively"

    return {
        "model": model,
        "scenario": scenario,
        "member": member,
        "variable": variable,
        "start_year": start_year,
        "end_year": end_year,
        "path": str(path.as_posix()),
    }, ""


def list_nc_files(raw_dir: Path) -> list[Path]:
    if not raw_dir.exists():
        return []
    return sorted(path for path in raw_dir.rglob("*") if path.is_file() and path.suffix.lower() == ".nc")


def build_manifest(raw_dir: Path) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    rows: list[dict[str, str]] = []
    unmatched_rows: list[dict[str, str]] = []

    for path in list_nc_files(raw_dir):
        parsed, reason = parse_metadata_from_filename(path)
        if parsed is None:
            unmatched_rows.append({"path": str(path.as_posix()), "reason": reason})
            continue
        rows.append(parsed)

    return rows, unmatched_rows


def write_manifest(rows: list[dict[str, str]], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "model",
        "scenario",
        "member",
        "variable",
        "start_year",
        "end_year",
        "path",
    ]
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_unmatched(rows: list[dict[str, str]], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["path", "reason"]
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()
    raw_dir = Path(args.raw_dir)
    output = Path(args.output)
    unmatched_output = Path(args.unmatched_output)

    if not raw_dir.exists():
        logging.warning("Raw directory does not exist yet: %s", raw_dir)

    rows, unmatched_rows = build_manifest(raw_dir)
    if not rows:
        logging.warning("No parseable NetCDF files found under %s", raw_dir)

    write_manifest(rows, output)
    write_unmatched(unmatched_rows, unmatched_output)
    logging.info("Wrote manifest with %d entries to %s", len(rows), output)
    logging.info("Wrote unmatched file list with %d entries to %s", len(unmatched_rows), unmatched_output)


if __name__ == "__main__":
    main()
