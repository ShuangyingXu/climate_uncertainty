"""Unit handling for Step 02 preprocessing."""

from __future__ import annotations

import xarray as xr


CELSIUS_MARKERS = {"c", "degc", "degree_celsius", "degrees_celsius", "celsius", "°c"}
KELVIN_MARKERS = {"k", "kelvin"}


def ensure_tas_in_celsius(tas: xr.DataArray) -> xr.DataArray:
	"""Return tas in Celsius. Converts from Kelvin if needed."""
	units_raw = str(tas.attrs.get("units", "")).strip().lower()
	units_norm = units_raw.replace(" ", "").replace("/", "")

	if any(marker in units_norm for marker in CELSIUS_MARKERS):
		return tas

	if any(marker in units_norm for marker in KELVIN_MARKERS):
		converted = tas - 273.15
		converted.attrs = dict(tas.attrs)
		converted.attrs["units"] = "degC"
		return converted

	raise ValueError(
		"tas units are missing or unsupported; expected Celsius or Kelvin, "
		f"got '{tas.attrs.get('units', '')}'."
	)
