"""Compute baseline regional JJA temperature for Step 03."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

KEY_COLUMNS: tuple[str, ...] = ("model", "member", "region")
REQUIRED_ANNUAL_COLUMNS: tuple[str, ...] = ("model", "member", "year", "region", "jja_mean_temperature")


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def _normalize_year_column(data: pd.DataFrame) -> pd.DataFrame:
	frame = data.copy()
	try:
		frame["year"] = frame["year"].astype(int)
	except (TypeError, ValueError) as exc:
		raise ValueError("Column 'year' must be integer-like.") from exc
	return frame


def compute_baseline_table(
	annual_temperature: pd.DataFrame,
	baseline_start_year: int,
	baseline_end_year: int,
	baseline_label: str,
) -> pd.DataFrame:
	"""Compute baseline mean I_{m,r,P0,R} from annual regional JJA temperature."""
	_require_columns(annual_temperature, REQUIRED_ANNUAL_COLUMNS)
	annual = _normalize_year_column(annual_temperature)

	if annual.duplicated(subset=[*KEY_COLUMNS, "year"]).any():
		raise ValueError("Duplicate rows found for model/member/region/year in annual temperature input.")

	all_keys = annual.loc[:, KEY_COLUMNS].drop_duplicates().reset_index(drop=True)
	baseline_slice = annual.loc[
		(annual["year"] >= baseline_start_year) & (annual["year"] <= baseline_end_year),
		[*KEY_COLUMNS, "year", "jja_mean_temperature"],
	].copy()

	if baseline_slice.empty:
		raise ValueError(
			f"No annual rows found in baseline period {baseline_start_year}-{baseline_end_year}."
		)

	baseline_keys = baseline_slice.loc[:, KEY_COLUMNS].drop_duplicates()
	missing_keys = all_keys.merge(baseline_keys, on=list(KEY_COLUMNS), how="left", indicator=True)
	missing_keys = missing_keys.loc[missing_keys["_merge"] == "left_only", list(KEY_COLUMNS)]
	if not missing_keys.empty:
		examples = missing_keys.head(5).to_dict("records")
		raise ValueError(
			"Some model/member/region combinations have no baseline rows. "
			f"Examples: {examples}"
		)

	expected_years = set(range(baseline_start_year, baseline_end_year + 1))
	coverage_errors: list[str] = []
	for key_values, group in baseline_slice.groupby(list(KEY_COLUMNS), sort=False):
		observed = set(group["year"].tolist())
		if observed != expected_years:
			missing_years = sorted(expected_years - observed)
			extra_years = sorted(observed - expected_years)
			coverage_errors.append(
				f"{key_values}: missing={missing_years[:5]} extra={extra_years[:5]}"
			)

	if coverage_errors:
		raise ValueError(
			"Baseline coverage must include every year of P0 for every model/member/region. "
			f"Examples: {coverage_errors[:5]}"
		)

	baseline = (
		baseline_slice.groupby(list(KEY_COLUMNS), as_index=False)["jja_mean_temperature"]
		.mean()
		.rename(columns={"jja_mean_temperature": "baseline_jja_mean_temperature"})
	)
	baseline["baseline_period"] = baseline_label

	return baseline.loc[
		:, ["model", "member", "region", "baseline_period", "baseline_jja_mean_temperature"]
	].sort_values(["model", "member", "region"]).reset_index(drop=True)


def write_baseline_table(baseline: pd.DataFrame, output_path: Path) -> None:
	"""Write baseline table to CSV."""
	output_path.parent.mkdir(parents=True, exist_ok=True)
	baseline.to_csv(output_path, index=False)
