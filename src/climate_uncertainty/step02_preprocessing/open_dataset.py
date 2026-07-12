"""Open raw tas datasets for Step 02 preprocessing."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import xarray as xr


LAT_CANDIDATES = ("lat", "latitude")
LON_CANDIDATES = ("lon", "longitude")


@dataclass(frozen=True)
class OpenedTas:
	"""Opened tas data array and resolved coordinate names."""

	dataset: xr.Dataset
	data: xr.DataArray
	lat_name: str
	lon_name: str


def _find_coord_name(dataset: xr.Dataset, candidates: tuple[str, ...], label: str) -> str:
	for name in candidates:
		if name in dataset.coords:
			return name
		if name in dataset.variables and name != "time":
			return name
	raise ValueError(f"Missing {label} coordinate. Tried: {candidates}")


def open_tas_dataset(file_path: Path, variable_name: str = "tas") -> OpenedTas:
	"""Open one NetCDF file and return tas plus coordinate metadata."""
	dataset = xr.open_dataset(file_path)

	if variable_name not in dataset.data_vars:
		raise ValueError(f"{file_path.as_posix()}: variable '{variable_name}' not found.")

	if "time" not in dataset.coords:
		raise ValueError(f"{file_path.as_posix()}: missing time coordinate.")

	lat_name = _find_coord_name(dataset, LAT_CANDIDATES, "latitude")
	lon_name = _find_coord_name(dataset, LON_CANDIDATES, "longitude")

	data = dataset[variable_name]
	required_dims = {"time", lat_name, lon_name}
	if not required_dims.issubset(set(data.dims)):
		raise ValueError(
			f"{file_path.as_posix()}: expected dims {sorted(required_dims)}, got {list(data.dims)}"
		)

	return OpenedTas(dataset=dataset, data=data, lat_name=lat_name, lon_name=lon_name)
