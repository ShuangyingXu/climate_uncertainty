"""Compute internal variability metrics for Step 05."""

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

REQUIRED_PERIOD_MEAN_COLUMNS: tuple[str, ...] = (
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


def _validate_expected_models(data: pd.DataFrame) -> None:
	observed = set(data["model"].unique().tolist())
	expected = set(EXPECTED_MODELS)
	if observed != expected:
		raise ValueError(
			"Step 05 requires exactly five expected models. "
			f"Missing={sorted(expected - observed)}, Extra={sorted(observed - expected)}"
		)


def _validate_region_period_model_coverage(data: pd.DataFrame) -> None:
	coverage = (
		data.groupby(["region", "period_id"], as_index=False)["model"]
		.nunique()
		.rename(columns={"model": "model_count"})
	)
	if (coverage["model_count"] != EXPECTED_MODEL_COUNT).any():
		bad = coverage.loc[coverage["model_count"] != EXPECTED_MODEL_COUNT].head(5).to_dict("records")
		raise ValueError(
			"Each region/period must include all five models for equal model weighting. "
			f"Examples: {bad}"
		)


def compute_internal_variability(period_mean_warming: pd.DataFrame) -> pd.DataFrame:
	"""Compute U_internal as equal-weighted mean of within-model variances."""
	_require_columns(period_mean_warming, REQUIRED_PERIOD_MEAN_COLUMNS)
	frame = period_mean_warming.copy()
	if frame.empty:
		raise ValueError("Input period_mean_regional_jja_warming.csv is empty.")

	if frame.duplicated(subset=["model", "member", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/member/region/period_id in Step 05 input.")

	_validate_expected_models(frame)
	_validate_region_period_model_coverage(frame)

	within_model = (
		frame.groupby(["model", "region", "period_id", "period"], as_index=False)
		.agg(
			baseline_period=("baseline_period", "first"),
			member_count=("member", "nunique"),
			internal_variance_within_model=("period_mean_jja_warming", "var"),
		)
	)

	if (within_model["member_count"] < 2).any():
		bad = within_model.loc[within_model["member_count"] < 2].head(5).to_dict("records")
		raise ValueError(f"Within-model variance requires at least 2 members. Examples: {bad}")

	internal = (
		within_model.groupby(["region", "period_id", "period"], as_index=False)
		.agg(
			baseline_period=("baseline_period", "first"),
			internal_variance=("internal_variance_within_model", "mean"),
		)
	)
	internal["internal_sd"] = internal["internal_variance"] ** 0.5

	return internal.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"internal_variance",
			"internal_sd",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)
