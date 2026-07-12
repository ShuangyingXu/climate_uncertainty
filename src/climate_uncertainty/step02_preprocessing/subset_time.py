"""Time subsetting utilities for Step 02 preprocessing."""

from __future__ import annotations

import xarray as xr


def subset_year_range(data: xr.DataArray, start_year: int = 1995, end_year: int = 2100) -> xr.DataArray:
	"""Subset data to analysis years used downstream in the workflow."""
	subset = data.sel(time=data.time.dt.year >= start_year)
	subset = subset.sel(time=subset.time.dt.year <= end_year)

	if subset.sizes.get("time", 0) == 0:
		raise ValueError(f"No data in required year range {start_year}-{end_year}.")
	return subset


def select_jja_months(data: xr.DataArray) -> xr.DataArray:
	"""Select June-July-August monthly values."""
	subset = data.sel(time=data.time.dt.month.isin([6, 7, 8]))
	if subset.sizes.get("time", 0) == 0:
		raise ValueError("No JJA months (6,7,8) found in time coordinate.")
	return subset
