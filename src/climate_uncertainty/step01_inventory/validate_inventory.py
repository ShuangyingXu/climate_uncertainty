"""Validate Step 01 inventory output against workflow design requirements."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from climate_uncertainty.step01_inventory.parse_filenames import FileRecord
from climate_uncertainty.step01_inventory.scan_raw_files import UnmatchedFile

EXPECTED_MODEL_MEMBER_COUNTS: dict[str, int] = {
	"ACCESS-ESM1-5": 40,
	"CanESM5": 25,
	"CESM2(CMIP6)": 50,
	"E3SMv2": 21,
	"MPI-ESM1-2-LR": 30,
}


@dataclass(frozen=True)
class InventoryValidationResult:
	"""Validation results and inventory rows for output CSV."""

	inventory_rows: tuple[dict[str, str | int], ...]
	errors: tuple[str, ...]


def _member_covers_required_years(records: Iterable[FileRecord]) -> bool:
	records_list = list(records)
	has_combined = any(
		r.scenario == "historical_ssp370" and r.start_year <= 1995 and r.end_year >= 2100
		for r in records_list
	)
	has_historical = any(
		r.scenario == "historical" and r.start_year <= 1995 and r.end_year >= 2014
		for r in records_list
	)
	has_ssp370 = any(
		r.scenario == "ssp370" and r.start_year <= 2015 and r.end_year >= 2100
		for r in records_list
	)
	return has_combined or (has_historical and has_ssp370)


def validate_inventory(records: tuple[FileRecord, ...], unmatched: tuple[UnmatchedFile, ...]) -> InventoryValidationResult:
	"""Validate inventory from parsed records and build raw_data_inventory rows."""
	errors: list[str] = []

	if unmatched:
		errors.append(f"Found {len(unmatched)} unmatched file(s). See metadata/unmatched_files.csv.")

	non_tas = [r.path for r in records if r.variable != "tas"]
	if non_tas:
		errors.append(f"Found non-tas variable files ({len(non_tas)}). Step 01 expects tas only.")

	by_model_member: dict[tuple[str, str], list[FileRecord]] = {}
	for record in records:
		key = (record.model, record.member)
		by_model_member.setdefault(key, []).append(record)

	covered_members_by_model: dict[str, set[str]] = {m: set() for m in EXPECTED_MODEL_MEMBER_COUNTS}
	for (model, member), member_records in by_model_member.items():
		if model not in covered_members_by_model:
			continue
		if _member_covers_required_years(member_records):
			covered_members_by_model[model].add(member)

	inventory_rows: list[dict[str, str | int]] = []
	for model, expected_count in EXPECTED_MODEL_MEMBER_COUNTS.items():
		members_used = len(covered_members_by_model[model])
		if members_used == expected_count:
			file_status = "ok"
		elif members_used == 0:
			file_status = "missing_required_member_coverage"
			errors.append(
				f"{model}: no members satisfy required 1995-2100 coverage (expected {expected_count})."
			)
		else:
			file_status = f"member_count_mismatch(found={members_used},expected={expected_count})"
			errors.append(
				f"{model}: covered member count mismatch (found {members_used}, expected {expected_count})."
			)

		inventory_rows.append(
			{
				"model": model,
				"scenario": "SSP370",
				"variable": "tas",
				"members_used": members_used,
				"years_required": "1995--2100",
				"file_status": file_status,
			}
		)

	return InventoryValidationResult(inventory_rows=tuple(inventory_rows), errors=tuple(errors))
