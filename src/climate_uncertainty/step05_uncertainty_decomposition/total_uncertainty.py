"""Compute total uncertainty and core decomposition table for Step 05."""

from __future__ import annotations

import pandas as pd

REQUIRED_INTERNAL_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"internal_variance",
	"internal_sd",
)

REQUIRED_MODEL_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"multimodel_mean_warming",
	"model_variance",
	"model_sd",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def compute_total_uncertainty(internal_variability: pd.DataFrame, model_uncertainty: pd.DataFrame) -> pd.DataFrame:
	"""Compute U_total = U_internal + U_model and total SD."""
	_require_columns(internal_variability, REQUIRED_INTERNAL_COLUMNS)
	_require_columns(model_uncertainty, REQUIRED_MODEL_COLUMNS)

	internal = internal_variability.copy()
	model = model_uncertainty.copy()

	merged = internal.merge(
		model,
		on=["region", "period_id", "period", "baseline_period"],
		how="inner",
		validate="one_to_one",
	)
	if merged.empty:
		raise ValueError("Failed to merge internal variability and model uncertainty tables.")

	merged["total_variance"] = merged["internal_variance"] + merged["model_variance"]
	merged["total_sd"] = merged["total_variance"] ** 0.5

	return merged.loc[
		:,
		[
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
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)
