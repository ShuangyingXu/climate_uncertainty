"""Run Step 01 inventory workflow and write metadata CSV outputs."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from climate_uncertainty.step01_inventory.parse_filenames import FileRecord
from climate_uncertainty.step01_inventory.scan_raw_files import ScanResult, UnmatchedFile, scan_raw_netcdf_files
from climate_uncertainty.step01_inventory.validate_inventory import InventoryValidationResult, validate_inventory


@dataclass(frozen=True)
class InventoryRunResult:
	"""Summary of Step 01 run outputs."""

	manifest_path: Path
	raw_inventory_path: Path
	unmatched_path: Path | None
	parsed_count: int
	unmatched_count: int
	errors: tuple[str, ...]


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str | int]]) -> None:
	path.parent.mkdir(parents=True, exist_ok=True)
	with path.open("w", encoding="utf-8", newline="") as handle:
		writer = csv.DictWriter(handle, fieldnames=fieldnames)
		writer.writeheader()
		writer.writerows(rows)


def _manifest_rows(records: tuple[FileRecord, ...]) -> list[dict[str, str | int]]:
	sorted_records = sorted(
		records,
		key=lambda r: (r.model, r.member, r.scenario, r.start_year, r.end_year, r.path),
	)
	rows: list[dict[str, str | int]] = []
	for record in sorted_records:
		rows.append(
			{
				"model": record.model,
				"scenario": record.scenario,
				"member": record.member,
				"variable": record.variable,
				"start_year": record.start_year,
				"end_year": record.end_year,
				"path": record.path,
			}
		)
	return rows


def _unmatched_rows(unmatched: tuple[UnmatchedFile, ...]) -> list[dict[str, str]]:
	sorted_unmatched = sorted(unmatched, key=lambda u: (u.path, u.reason))
	return [{"path": item.path, "reason": item.reason} for item in sorted_unmatched]


def run_inventory_step(
	project_root: Path,
	raw_root: Path | None = None,
	metadata_dir: Path | None = None,
	strict: bool = True,
) -> InventoryRunResult:
	"""Execute Step 01 and write workflow-defined metadata outputs."""
	resolved_root = project_root.resolve()
	resolved_raw_root = (resolved_root / "data" / "raw") if raw_root is None else raw_root.resolve()
	resolved_metadata_dir = (
		(resolved_root / "metadata") if metadata_dir is None else metadata_dir.resolve()
	)

	scan_result: ScanResult = scan_raw_netcdf_files(resolved_root, resolved_raw_root)
	validation: InventoryValidationResult = validate_inventory(
		scan_result.parsed_records,
		scan_result.unmatched_files,
	)

	manifest_path = resolved_metadata_dir / "data_manifest.csv"
	raw_inventory_path = resolved_metadata_dir / "raw_data_inventory.csv"
	unmatched_path = resolved_metadata_dir / "unmatched_files.csv"

	_write_csv(
		manifest_path,
		["model", "scenario", "member", "variable", "start_year", "end_year", "path"],
		_manifest_rows(scan_result.parsed_records),
	)

	_write_csv(
		raw_inventory_path,
		["model", "scenario", "variable", "members_used", "years_required", "file_status"],
		list(validation.inventory_rows),
	)

	output_unmatched_path: Path | None
	if scan_result.unmatched_files:
		_write_csv(unmatched_path, ["path", "reason"], _unmatched_rows(scan_result.unmatched_files))
		output_unmatched_path = unmatched_path
	else:
		if unmatched_path.exists():
			unmatched_path.unlink()
		output_unmatched_path = None

	if strict and validation.errors:
		joined = "\n".join(f"- {message}" for message in validation.errors)
		raise ValueError(f"Step 01 inventory validation failed:\n{joined}")

	return InventoryRunResult(
		manifest_path=manifest_path,
		raw_inventory_path=raw_inventory_path,
		unmatched_path=output_unmatched_path,
		parsed_count=len(scan_result.parsed_records),
		unmatched_count=len(scan_result.unmatched_files),
		errors=validation.errors,
	)
