"""Area weighting helpers for Step 02 preprocessing."""

from __future__ import annotations

import numpy as np
import xarray as xr


def latitude_cosine_weights(lat: xr.DataArray, lon: xr.DataArray) -> xr.DataArray:
	"""Build 2D cosine-latitude weights on the lat-lon grid."""
	lat_2d, lon_2d = xr.broadcast(lat, lon)
	del lon_2d
	return np.cos(np.deg2rad(lat_2d))


def normalized_region_weights(region_mask: xr.DataArray, base_weights: xr.DataArray) -> xr.DataArray:
	"""Mask and normalize area weights inside one region."""
	masked_weights = xr.where(region_mask, base_weights, 0.0)
	denom = masked_weights.sum()
	if float(denom) <= 0.0:
		raise ValueError("Region mask has zero weighted area on this grid.")
	return masked_weights / denom
