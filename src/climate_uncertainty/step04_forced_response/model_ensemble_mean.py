"""Compute model-specific ensemble mean warming for Step 04."""

from __future__ import annotations

import pandas as pd

REQUIRED_INPUT_COLUMNS: tuple[str, ...] = (
	"model",
	"member",
	"region",
	"period_id",
	"period",
	"baseline_period",
	"period_mean_jja_warming",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def compute_model_ensemble_mean(period_mean_warming: pd.DataFrame) -> pd.DataFrame:
	"""Compute model-specific ensemble mean warming over members for each region/period."""
	_require_columns(period_mean_warming, REQUIRED_INPUT_COLUMNS)

	frame = period_mean_warming.copy()
	if frame.empty:
		raise ValueError("Step 04 input is empty: period_mean_regional_jja_warming.csv has no rows.")

	duplicate_key = ["model", "member", "region", "period_id"]
	if frame.duplicated(subset=duplicate_key).any():
		raise ValueError(
			"Duplicate rows found for model/member/region/period_id in Step 04 input."
		)

	model_means = (
		frame.groupby(["model", "region", "period_id", "period"], as_index=False)
		.agg(
			baseline_period=("baseline_period", "first"),
			model_ensemble_mean_warming=("period_mean_jja_warming", "mean"),
			member_count=("member", "nunique"),
		)
	)

	if (model_means["member_count"] <= 0).any():
		raise ValueError("Invalid member_count <= 0 encountered when computing model ensemble means.")

	return model_means.sort_values(["model", "region", "period_id"]).reset_index(drop=True)
