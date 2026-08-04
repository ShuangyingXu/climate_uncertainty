"""Compute equal-model-weighted threshold exceedance probabilities for Step 06."""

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
DEFAULT_THRESHOLDS_C: tuple[float, float] = (2.0, 3.0)

REQUIRED_PERIOD_MEAN_COLUMNS: tuple[str, ...] = (
	"model",
	"member",
	"region",
	"period_id",
	"period",
	"baseline_period",
	"period_mean_jja_warming",
)

REQUIRED_UNCERTAINTY_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"multimodel_mean_warming",
	"total_sd",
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
			"Step 06 requires exactly five expected models. "
			f"Missing={sorted(expected - observed)}, Extra={sorted(observed - expected)}"
		)


def _validate_region_period_model_coverage(data: pd.DataFrame, *, context: str) -> None:
	coverage = (
		data.groupby(["region", "period_id"], as_index=False)["model"]
		.nunique()
		.rename(columns={"model": "model_count"})
	)
	if (coverage["model_count"] != EXPECTED_MODEL_COUNT).any():
		bad = coverage.loc[coverage["model_count"] != EXPECTED_MODEL_COUNT].head(5).to_dict("records")
		raise ValueError(
			f"Each region/period must include all five models for {context}. "
			f"Examples: {bad}"
		)


def compute_threshold_exceedance_probabilities(
	period_mean_warming: pd.DataFrame,
	uncertainty_decomposition: pd.DataFrame,
	thresholds_c: tuple[float, ...] = DEFAULT_THRESHOLDS_C,
) -> pd.DataFrame:
	"""Compute model-level exceedance first, then equally average across models."""
	_require_columns(period_mean_warming, REQUIRED_PERIOD_MEAN_COLUMNS)
	_require_columns(uncertainty_decomposition, REQUIRED_UNCERTAINTY_COLUMNS)

	if not thresholds_c:
		raise ValueError("At least one threshold is required.")

	warming = period_mean_warming.copy()
	if warming.empty:
		raise ValueError("Input period_mean_regional_jja_warming.csv is empty.")
	if warming.duplicated(subset=["model", "member", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/member/region/period_id in Step 06 input.")
	_validate_expected_models(warming)
	_validate_region_period_model_coverage(warming, context="threshold exceedance probabilities")

	summary = uncertainty_decomposition.copy()
	if summary.empty:
		raise ValueError("Input uncertainty_decomposition.csv is empty.")
	if summary.duplicated(subset=["region", "period_id"]).any():
		raise ValueError("Duplicate rows found for region/period_id in uncertainty_decomposition.csv.")
	if (summary["total_sd"] <= 0.0).any():
		bad = summary.loc[summary["total_sd"] <= 0.0, ["region", "period_id"]].head(5).to_dict("records")
		raise ValueError(f"total_sd must be > 0 for threshold table diagnostics. Examples: {bad}")

	model_level_tables: list[pd.DataFrame] = []
	for threshold in thresholds_c:
		temp = warming.copy()
		temp["threshold_c"] = float(threshold)
		temp["exceeds"] = temp["period_mean_jja_warming"] > float(threshold)
		model_level = (
			temp.groupby(["model", "region", "period_id", "period", "baseline_period", "threshold_c"], as_index=False)
			.agg(model_exceedance_probability=("exceeds", "mean"))
		)
		model_level_tables.append(model_level)

	model_threshold_probability = pd.concat(model_level_tables, ignore_index=True)

	coverage = (
		model_threshold_probability.groupby(["region", "period_id", "threshold_c"], as_index=False)["model"]
		.nunique()
		.rename(columns={"model": "model_count"})
	)
	if (coverage["model_count"] != EXPECTED_MODEL_COUNT).any():
		bad = coverage.loc[coverage["model_count"] != EXPECTED_MODEL_COUNT].head(5).to_dict("records")
		raise ValueError(
			"Each region/period/threshold must include all five models after model-level aggregation. "
			f"Examples: {bad}"
		)

	equal_model_probability = (
		model_threshold_probability.groupby(
			["region", "period_id", "period", "baseline_period", "threshold_c"],
			as_index=False,
		)
		.agg(exceedance_probability=("model_exceedance_probability", "mean"))
	)

	merged = equal_model_probability.merge(
		summary.loc[
			:,
			[
				"region",
				"period_id",
				"period",
				"baseline_period",
				"multimodel_mean_warming",
				"total_sd",
			],
		],
		on=["region", "period_id", "period", "baseline_period"],
		how="inner",
		validate="many_to_one",
	)
	if merged.empty:
		raise ValueError("Failed to merge threshold probabilities with uncertainty summary terms.")

	merged["total_snr"] = merged["multimodel_mean_warming"].abs() / merged["total_sd"]

	return merged.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"threshold_c",
			"exceedance_probability",
			"multimodel_mean_warming",
			"total_sd",
			"total_snr",
		],
	].sort_values(["region", "period_id", "threshold_c"]).reset_index(drop=True)
