"""Compute uncertainty contribution rates for Step 05."""

from __future__ import annotations

import pandas as pd

REQUIRED_TOTAL_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"multimodel_mean_warming",
	"internal_variance",
	"model_variance",
	"total_variance",
	"internal_sd",
	"model_sd",
	"total_sd",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def compute_contribution_rates(total_uncertainty: pd.DataFrame) -> pd.DataFrame:
	"""Compute contribution rates C_internal and C_model as component/total."""
	_require_columns(total_uncertainty, REQUIRED_TOTAL_COLUMNS)
	frame = total_uncertainty.copy()

	if (frame["total_variance"] <= 0.0).any():
		bad = frame.loc[frame["total_variance"] <= 0.0, ["region", "period_id"]].head(5).to_dict("records")
		raise ValueError(f"Total variance must be > 0 to compute contribution rates. Examples: {bad}")

	frame["internal_contribution"] = frame["internal_variance"] / frame["total_variance"]
	frame["model_contribution"] = frame["model_variance"] / frame["total_variance"]

	frame["internal_contribution_percent"] = frame["internal_contribution"] * 100.0
	frame["model_contribution_percent"] = frame["model_contribution"] * 100.0

	return frame.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"internal_variance",
			"model_variance",
			"total_variance",
			"internal_contribution",
			"model_contribution",
			"internal_contribution_percent",
			"model_contribution_percent",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)
