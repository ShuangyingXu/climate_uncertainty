"""Compute equal-model-weighted mixture prediction ranges for Step 06 diagnostics."""

from __future__ import annotations

import numpy as np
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

REQUIRED_FORCED_RESPONSE_COLUMNS: tuple[str, ...] = (
	"model",
	"region",
	"period_id",
	"period",
	"baseline_period",
	"multimodel_mean_warming",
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


def _prepare_multimodel_mean(forced_response: pd.DataFrame) -> pd.DataFrame:
	_require_columns(forced_response, REQUIRED_FORCED_RESPONSE_COLUMNS)
	frame = forced_response.copy()
	if frame.empty:
		raise ValueError("Input model_forced_response.csv is empty.")

	if frame.duplicated(subset=["model", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/region/period_id in model_forced_response.csv.")

	_validate_expected_models(frame)
	_validate_region_period_model_coverage(frame, context="multimodel mean in prediction ranges")

	consistency = (
		frame.groupby(["region", "period_id"], as_index=False)["multimodel_mean_warming"]
		.nunique()
		.rename(columns={"multimodel_mean_warming": "n_values"})
	)
	if (consistency["n_values"] != 1).any():
		bad = consistency.loc[consistency["n_values"] != 1].head(5).to_dict("records")
		raise ValueError(
			"multimodel_mean_warming must be identical across models for each region/period. "
			f"Examples: {bad}"
		)

	return (
		frame.groupby(["region", "period_id", "period", "baseline_period"], as_index=False)
		.agg(multimodel_mean_warming=("multimodel_mean_warming", "first"))
		.sort_values(["region", "period_id"])
		.reset_index(drop=True)
	)


def _weighted_inverse_cdf_quantile(values: np.ndarray, weights: np.ndarray, q: float) -> float:
	"""Return F^{-1}(q) where F is the weighted empirical CDF."""
	if values.size == 0:
		raise ValueError("Cannot compute weighted quantile on an empty array.")
	if values.size != weights.size:
		raise ValueError("values and weights must have the same length for weighted quantiles.")
	if not 0.0 <= q <= 1.0:
		raise ValueError(f"Quantile level must be in [0, 1]. Received: {q}")

	sorted_idx = np.argsort(values, kind="mergesort")
	sorted_values = values[sorted_idx]
	sorted_weights = weights[sorted_idx]

	total_weight = float(sorted_weights.sum())
	if total_weight <= 0.0:
		raise ValueError("Total weight must be positive for weighted quantiles.")

	cdf = np.cumsum(sorted_weights / total_weight)
	idx = int(np.searchsorted(cdf, q, side="left"))
	if idx >= sorted_values.size:
		idx = sorted_values.size - 1
	return float(sorted_values[idx])


def compute_prediction_ranges(
	period_mean_warming: pd.DataFrame,
	forced_response: pd.DataFrame,
) -> pd.DataFrame:
	"""Compute equal-model-weighted mixture 5/50/95 quantiles and 90% range width."""
	_require_columns(period_mean_warming, REQUIRED_PERIOD_MEAN_COLUMNS)
	frame = period_mean_warming.copy()
	if frame.empty:
		raise ValueError("Input period_mean_regional_jja_warming.csv is empty.")

	if frame.duplicated(subset=["model", "member", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/member/region/period_id in Step 06 input.")

	_validate_expected_models(frame)
	_validate_region_period_model_coverage(frame, context="prediction-range quantiles")
	if frame["period_mean_jja_warming"].isna().any():
		raise ValueError("Missing period_mean_jja_warming values found in Step 06 input.")

	rows: list[dict[str, float | str]] = []
	for (region, period_id, period, baseline_period), group in frame.groupby(
		["region", "period_id", "period", "baseline_period"],
		as_index=False,
	):
		model_member_counts = group.groupby("model")["member"].count()
		if (model_member_counts <= 0).any():
			bad = model_member_counts.loc[model_member_counts <= 0].to_dict()
			raise ValueError(f"Each model must have at least one member. Examples: {bad}")

		weights = group["model"].map(
			lambda model: 1.0 / (EXPECTED_MODEL_COUNT * float(model_member_counts.loc[model]))
		)
		weight_by_model = group.assign(weight=weights).groupby("model")["weight"].sum()
		if not np.allclose(
			weight_by_model.to_numpy(dtype=float),
			np.full(shape=EXPECTED_MODEL_COUNT, fill_value=1.0 / EXPECTED_MODEL_COUNT, dtype=float),
			atol=1e-12,
		):
			bad = weight_by_model.to_dict()
			raise ValueError(
				"Equal model weighting failed while building mixture quantiles. "
				f"Model weights: {bad}"
			)

		values = group["period_mean_jja_warming"].to_numpy(dtype=float)
		weights_array = weights.to_numpy(dtype=float)
		q05 = _weighted_inverse_cdf_quantile(values, weights_array, 0.05)
		q50 = _weighted_inverse_cdf_quantile(values, weights_array, 0.50)
		q95 = _weighted_inverse_cdf_quantile(values, weights_array, 0.95)

		rows.append(
			{
				"region": str(region),
				"period_id": str(period_id),
				"period": str(period),
				"baseline_period": str(baseline_period),
				"quantile_05": q05,
				"quantile_50": q50,
				"quantile_95": q95,
				"prediction_range_90_width": q95 - q05,
			}
		)

	weighted_quantiles = pd.DataFrame(rows).sort_values(["region", "period_id"]).reset_index(drop=True)

	multimodel_mean = _prepare_multimodel_mean(forced_response)
	merged = weighted_quantiles.merge(
		multimodel_mean,
		on=["region", "period_id", "period", "baseline_period"],
		how="inner",
		validate="one_to_one",
	)
	if merged.empty:
		raise ValueError("Failed to merge prediction ranges with multi-model mean warming.")

	return merged.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"multimodel_mean_warming",
			"quantile_05",
			"quantile_50",
			"quantile_95",
			"prediction_range_90_width",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)
