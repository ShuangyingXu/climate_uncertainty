"""Compute model uncertainty metrics for Step 05."""

from __future__ import annotations

import pandas as pd

EXPECTED_MODELS: tuple[str, ...] = (
	"ACCESS-ESM1-5",
	"CanESM5",
	"CESM2(CMIP6)",
	"E3SMv2",
	"MPI-ESM1-2-LR",
)
EXPECTED_MODEL_COUNT = 5

REQUIRED_FORCED_RESPONSE_COLUMNS: tuple[str, ...] = (
	"model",
	"region",
	"period_id",
	"period",
	"baseline_period",
	"model_ensemble_mean_warming",
	"multimodel_mean_warming",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def compute_model_uncertainty(forced_response: pd.DataFrame) -> pd.DataFrame:
	"""Compute U_model as variance across model ensemble means (sample variance, ddof=1)."""
	_require_columns(forced_response, REQUIRED_FORCED_RESPONSE_COLUMNS)
	frame = forced_response.copy()
	if frame.empty:
		raise ValueError("Input model_forced_response.csv is empty.")

	if frame.duplicated(subset=["model", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/region/period_id in model_forced_response.csv.")

	observed_models = set(frame["model"].unique().tolist())
	expected_models = set(EXPECTED_MODELS)
	if observed_models != expected_models:
		raise ValueError(
			"Step 05 requires exactly the expected five models. "
			f"Missing={sorted(expected_models - observed_models)}, Extra={sorted(observed_models - expected_models)}"
		)

	coverage = (
		frame.groupby(["region", "period_id"], as_index=False)["model"]
		.nunique()
		.rename(columns={"model": "model_count"})
	)
	if (coverage["model_count"] != EXPECTED_MODEL_COUNT).any():
		bad = coverage.loc[coverage["model_count"] != EXPECTED_MODEL_COUNT].head(5).to_dict("records")
		raise ValueError(
			"Each region/period must include all five models to compute model uncertainty. "
			f"Examples: {bad}"
		)

	model_uncertainty = (
		frame.groupby(["region", "period_id", "period"], as_index=False)
		.agg(
			baseline_period=("baseline_period", "first"),
			multimodel_mean_warming=("multimodel_mean_warming", "first"),
			model_variance=("model_ensemble_mean_warming", "var"),
		)
	)
	model_uncertainty["model_sd"] = model_uncertainty["model_variance"] ** 0.5

	return model_uncertainty.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"multimodel_mean_warming",
			"model_variance",
			"model_sd",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)
