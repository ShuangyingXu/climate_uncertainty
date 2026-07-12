"""Scan raw NetCDF files and parse filename metadata for Step 01."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from climate_uncertainty.step01_inventory.parse_filenames import FileRecord, parse_nc_filename


@dataclass(frozen=True)
class UnmatchedFile:
	"""A raw file that could not be parsed into the expected metadata schema."""

	path: str
	reason: str


@dataclass(frozen=True)
class ScanResult:
	"""Result container for raw scan and parse stage."""

	parsed_records: tuple[FileRecord, ...]
	unmatched_files: tuple[UnmatchedFile, ...]


def scan_raw_netcdf_files(project_root: Path, raw_root: Path) -> ScanResult:
	"""Scan ``raw_root`` recursively for ``*.nc`` files and parse each filename."""
	parsed: list[FileRecord] = []
	unmatched: list[UnmatchedFile] = []

	for nc_path in sorted(raw_root.rglob("*.nc")):
		try:
			relative = nc_path.relative_to(project_root).as_posix()
		except ValueError:
			relative = nc_path.as_posix()

		record, reason = parse_nc_filename(nc_path, relative)
		if record is not None:
			parsed.append(record)
		else:
			unmatched.append(UnmatchedFile(path=relative, reason=reason or "unknown_parse_error"))

	return ScanResult(parsed_records=tuple(parsed), unmatched_files=tuple(unmatched))
