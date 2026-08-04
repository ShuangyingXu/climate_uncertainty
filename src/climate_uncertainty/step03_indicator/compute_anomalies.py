"""Compute annual regional JJA anomalies for Step 03."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

KEY_COLUMNS: tuple[str, ...] = ("model", "member", "region")
REQUIRED_ANNUAL_COLUMNS: tuple[str, ...] = ("model", "member", "year", "region", "jja_mean_temperature")
REQUIRED_BASELINE_COLUMNS: tuple[str, ...] = (
	"model",
	"member",
	"region",
	"baseline_period",
	"baseline_jja_mean_temperature",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def compute_annual_anomalies(annual_temperature: pd.DataFrame, baseline: pd.DataFrame) -> pd.DataFrame:
	"""Compute Delta I_{m,r,y,R} = I_{m,r,y,R} - I_{m,r,P0,R}."""
	_require_columns(annual_temperature, REQUIRED_ANNUAL_COLUMNS)
	_require_columns(baseline, REQUIRED_BASELINE_COLUMNS)

	annual = annual_temperature.copy()
	baseline_unique = baseline.drop_duplicates(subset=list(KEY_COLUMNS))
	if len(baseline_unique) != len(baseline):
		raise ValueError("Baseline table has duplicate model/member/region rows.")

	merged = annual.merge(baseline, on=list(KEY_COLUMNS), how="left", validate="many_to_one")
	if merged["baseline_jja_mean_temperature"].isna().any():
		missing = merged.loc[merged["baseline_jja_mean_temperature"].isna(), list(KEY_COLUMNS)]
		examples = missing.drop_duplicates().head(5).to_dict("records")
		raise ValueError(f"Missing baseline values for annual rows. Examples: {examples}")

	merged["jja_temperature_anomaly"] = (
		merged["jja_mean_temperature"] - merged["baseline_jja_mean_temperature"]
	)

	return merged.loc[
		:,
		[
			"model",
			"member",
			"year",
			"region",
			"baseline_period",
			"jja_mean_temperature",
			"baseline_jja_mean_temperature",
			"jja_temperature_anomaly",
		],
	].sort_values(["model", "member", "year", "region"]).reset_index(drop=True)


def write_anomalies_table(anomalies: pd.DataFrame, output_path: Path) -> None:
	"""Write annual anomalies table to CSV."""
	output_path.parent.mkdir(parents=True, exist_ok=True)
	anomalies.to_csv(output_path, index=False)
