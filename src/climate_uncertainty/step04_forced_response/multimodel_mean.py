"""Compute equal-weight multi-model mean warming for Step 04."""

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

REQUIRED_MODEL_MEAN_COLUMNS: tuple[str, ...] = (
	"model",
	"region",
	"period_id",
	"period",
	"baseline_period",
	"model_ensemble_mean_warming",
	"member_count",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def _validate_model_coverage(model_means: pd.DataFrame) -> None:
	observed_models = set(model_means["model"].unique().tolist())
	expected_models = set(EXPECTED_MODELS)
	if observed_models != expected_models:
		missing_models = sorted(expected_models - observed_models)
		extra_models = sorted(observed_models - expected_models)
		raise ValueError(
			"Step 04 requires exactly the expected five models. "
			f"Missing={missing_models}, Extra={extra_models}."
		)

	coverage = (
		model_means.groupby(["region", "period_id"], as_index=False)["model"]
		.nunique()
		.rename(columns={"model": "model_count"})
	)
	if (coverage["model_count"] != EXPECTED_MODEL_COUNT).any():
		bad = coverage.loc[coverage["model_count"] != EXPECTED_MODEL_COUNT].head(5).to_dict("records")
		raise ValueError(
			"Each region/period must include all five models for equal-weight multi-model means. "
			f"Examples: {bad}"
		)


def attach_multimodel_mean(model_means: pd.DataFrame) -> pd.DataFrame:
	"""Attach equal-weight multi-model mean to each model-specific forced response row."""
	_require_columns(model_means, REQUIRED_MODEL_MEAN_COLUMNS)
	if model_means.empty:
		raise ValueError("Model ensemble means are empty; cannot compute multi-model mean.")

	frame = model_means.copy()
	if frame.duplicated(subset=["model", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found in model ensemble means for model/region/period_id.")

	_validate_model_coverage(frame)

	multimodel = (
		frame.groupby(["region", "period_id", "period", "baseline_period"], as_index=False)
		.agg(multimodel_mean_warming=("model_ensemble_mean_warming", "mean"))
	)

	merged = frame.merge(
		multimodel,
		on=["region", "period_id", "period", "baseline_period"],
		how="left",
		validate="many_to_one",
	)
	if merged["multimodel_mean_warming"].isna().any():
		raise ValueError("Failed to attach multimodel_mean_warming for some rows.")

	return merged.loc[
		:,
		[
			"model",
			"region",
			"period_id",
			"period",
			"baseline_period",
			"member_count",
			"model_ensemble_mean_warming",
			"multimodel_mean_warming",
		],
	].sort_values(["model", "region", "period_id"]).reset_index(drop=True)
