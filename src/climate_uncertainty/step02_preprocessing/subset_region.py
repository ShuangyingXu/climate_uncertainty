"""Region handling for Step 02 preprocessing."""

from __future__ import annotations

from pathlib import Path

import regionmask
import xarray as xr
import yaml


def load_region_codes(regions_yaml_path: Path) -> list[str]:
	"""Load target region codes from metadata/regions.yml."""
	with regions_yaml_path.open("r", encoding="utf-8") as handle:
		content = yaml.safe_load(handle) or {}

	region_block = content.get("regions")
	if not isinstance(region_block, dict) or not region_block:
		raise ValueError(f"{regions_yaml_path.as_posix()}: missing non-empty 'regions' mapping.")

	codes = list(region_block.keys())
	return codes


def build_region_masks(
	lat: xr.DataArray,
	lon: xr.DataArray,
	region_codes: list[str],
) -> dict[str, xr.DataArray]:
	"""Build AR6 land-region masks for requested region codes."""
	ar6 = regionmask.defined_regions.ar6.land
	abbr_to_index = {abbr: idx for idx, abbr in enumerate(ar6.abbrevs)}

	missing_codes = [code for code in region_codes if code not in abbr_to_index]
	if missing_codes:
		raise ValueError(f"Unknown AR6 region code(s): {missing_codes}")

	mask_3d = ar6.mask_3D(lon, lat)

	masks: dict[str, xr.DataArray] = {}
	for code in region_codes:
		region_index = abbr_to_index[code]
		region_mask = mask_3d.sel(region=region_index)
		masks[code] = region_mask

	return masks
