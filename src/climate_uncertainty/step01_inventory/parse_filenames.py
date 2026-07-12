"""Parse raw MMLEAv2 NetCDF filenames for Step 01 inventory."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

STANDARD_MEMBER_PATTERN = re.compile(r"^r\d+i\d+p\d+f\d+$", re.IGNORECASE)
CESM_MEMBER_PATTERN = re.compile(r"^\d+\.\d+i\d+p\d+f\d+$", re.IGNORECASE)
TIMERANGE_PATTERN = re.compile(r"^(\d{6})-(\d{6})$")

MODEL_ALIASES: dict[str, str] = {
	"ACCESS-ESM1-5": "ACCESS-ESM1-5",
	"CanESM5": "CanESM5",
	"CESM2_cmip6": "CESM2(CMIP6)",
	"E3SMv2": "E3SMv2",
	"MPI-ESM1-2-LR": "MPI-ESM1-2-LR",
}

ALLOWED_SCENARIOS = {"historical", "ssp370", "historical_ssp370"}


@dataclass(frozen=True)
class FileRecord:
	"""Structured representation of a raw input filename."""

	model: str
	scenario: str
	member: str
	variable: str
	start_year: int
	end_year: int
	path: str


def _is_valid_member(member: str) -> bool:
	return bool(STANDARD_MEMBER_PATTERN.match(member) or CESM_MEMBER_PATTERN.match(member))


def parse_nc_filename(file_path: Path, relative_path: str) -> tuple[FileRecord | None, str | None]:
	"""Parse one NetCDF filename into a FileRecord.

	Returns (record, None) on success or (None, reason) on parse failure.
	"""
	if file_path.suffix.lower() != ".nc":
		return None, "not_netcdf"

	parts = file_path.stem.split("_")
	if len(parts) < 7:
		return None, "too_few_tokens"

	variable = parts[0]
	member = parts[-3]
	timerange = parts[-1]

	if not _is_valid_member(member):
		return None, "invalid_member_token"

	match = TIMERANGE_PATTERN.match(timerange)
	if match is None:
		return None, "invalid_timerange_token"

	start_year = int(match.group(1)[:4])
	end_year = int(match.group(2)[:4])
	if end_year < start_year:
		return None, "invalid_year_order"

	# Structure from right: [... model/scenario tokens ..., member, grid, yyyymm-yyyymm]
	core_tokens = parts[2:-3]
	if not core_tokens:
		return None, "missing_model_and_scenario_tokens"

	scenario: str
	model_tokens: list[str]
	if len(core_tokens) >= 2 and core_tokens[-2:] == ["historical", "ssp370"]:
		scenario = "historical_ssp370"
		model_tokens = core_tokens[:-2]
	elif core_tokens[-1] in {"historical", "ssp370"}:
		scenario = core_tokens[-1]
		model_tokens = core_tokens[:-1]
	else:
		return None, "missing_expected_scenario_token"

	if scenario not in ALLOWED_SCENARIOS:
		return None, "unsupported_scenario"

	if not model_tokens:
		return None, "missing_model_token"

	model_raw = "_".join(model_tokens)
	model = MODEL_ALIASES.get(model_raw)
	if model is None:
		return None, f"unknown_model_token:{model_raw}"

	return (
		FileRecord(
			model=model,
			scenario=scenario,
			member=member,
			variable=variable,
			start_year=start_year,
			end_year=end_year,
			path=relative_path,
		),
		None,
	)
