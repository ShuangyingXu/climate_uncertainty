"""Compute annual regional JJA mean temperature for Step 02."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd
import xarray as xr

from climate_uncertainty.step02_preprocessing.area_weights import (
	latitude_cosine_weights,
	normalized_region_weights,
)
from climate_uncertainty.step02_preprocessing.open_dataset import open_tas_dataset
from climate_uncertainty.step02_preprocessing.subset_region import build_region_masks, load_region_codes
from climate_uncertainty.step02_preprocessing.subset_time import select_jja_months, subset_year_range
from climate_uncertainty.step02_preprocessing.unit_handling import ensure_tas_in_celsius


@dataclass(frozen=True)
class PreprocessingResult:
	"""Result summary for Step 02 preprocessing run."""

	output_path: Path
	row_count: int
	file_count: int


def compute_day_weighted_annual_jja(tas_monthly: xr.DataArray) -> xr.DataArray:
	"""Compute day-weighted annual JJA from monthly tas."""
	jja = select_jja_months(tas_monthly)
	month_weights = jja.time.dt.days_in_month.astype("float64")

	weighted_sum = (jja * month_weights).groupby("time.year").sum(dim="time")
	weight_sum = month_weights.groupby("time.year").sum(dim="time")
	annual_jja = weighted_sum / weight_sum
	annual_jja.name = "jja_mean_temperature"
	return annual_jja


def _compute_rows_for_manifest_record(record: pd.Series, project_root: Path, region_codes: list[str]) -> list[dict[str, object]]:
	file_path = project_root / str(record["path"])
	opened = open_tas_dataset(file_path)
	try:
		tas = ensure_tas_in_celsius(opened.data)
		tas = subset_year_range(tas, start_year=1995, end_year=2100)
		annual_jja = compute_day_weighted_annual_jja(tas)

		lat = annual_jja[opened.lat_name]
		lon = annual_jja[opened.lon_name]
		base_weights = latitude_cosine_weights(lat, lon)
		region_masks = build_region_masks(lat, lon, region_codes)

		rows: list[dict[str, object]] = []
		for region_code in region_codes:
			region_weights = normalized_region_weights(region_masks[region_code], base_weights)
			regional_series = (annual_jja * region_weights).sum(dim=(opened.lat_name, opened.lon_name))

			for year_value, temp_value in zip(regional_series["year"].values, regional_series.values):
				rows.append(
					{
						"model": str(record["model"]),
						"member": str(record["member"]),
						"year": int(year_value),
						"region": region_code,
						"jja_mean_temperature": float(temp_value),
					}
				)
		return rows
	finally:
		opened.dataset.close()


def _deduplicate_rows(data: pd.DataFrame) -> pd.DataFrame:
	keys = ["model", "member", "year", "region"]
	duplicated = data.duplicated(subset=keys, keep=False)
	if not duplicated.any():
		return data

	duplicate_groups = data.loc[duplicated].groupby(keys, dropna=False)
	kept_rows: list[pd.Series] = []
	for _, group in duplicate_groups:
		spread = float(group["jja_mean_temperature"].max() - group["jja_mean_temperature"].min())
		if spread > 1e-8:
			raise ValueError(
				"Conflicting duplicate annual regional temperatures detected for the same model/member/year/region."
			)
		kept_rows.append(group.iloc[0])

	non_duplicate = data.loc[~duplicated]
	deduped_from_duplicates = pd.DataFrame(kept_rows)
	combined = pd.concat([non_duplicate, deduped_from_duplicates], ignore_index=True)
	return combined


def run_step02_preprocessing(
	project_root: Path,
	manifest_path: Path | None = None,
	regions_yaml_path: Path | None = None,
	output_path: Path | None = None,
) -> PreprocessingResult:
	"""Run Step 02 preprocessing and write annual regional JJA temperature CSV."""
	root = project_root.resolve()
	manifest = manifest_path.resolve() if manifest_path else root / "metadata" / "data_manifest.csv"
	regions_yaml = regions_yaml_path.resolve() if regions_yaml_path else root / "metadata" / "regions.yml"
	out_csv = output_path.resolve() if output_path else root / "data" / "interim" / "annual_regional_jja_temperature.csv"

	manifest_df = pd.read_csv(manifest)
	required_cols = {"model", "member", "variable", "path"}
	missing_cols = required_cols - set(manifest_df.columns)
	if missing_cols:
		raise ValueError(f"Manifest missing required column(s): {sorted(missing_cols)}")

	tas_manifest = manifest_df.loc[manifest_df["variable"] == "tas"].copy()
	if tas_manifest.empty:
		raise ValueError("Manifest has no tas rows for preprocessing.")

	region_codes = load_region_codes(regions_yaml)
	rows: list[dict[str, object]] = []
	for _, record in tas_manifest.iterrows():
		rows.extend(_compute_rows_for_manifest_record(record, root, region_codes))

	result_df = pd.DataFrame(rows)
	if result_df.empty:
		raise ValueError("No preprocessing output rows were generated.")

	result_df = _deduplicate_rows(result_df)
	result_df = result_df.sort_values(["model", "member", "year", "region"]).reset_index(drop=True)

	out_csv.parent.mkdir(parents=True, exist_ok=True)
	result_df.to_csv(out_csv, index=False)

	return PreprocessingResult(
		output_path=out_csv,
		row_count=len(result_df),
		file_count=len(tas_manifest),
	)
