"""Balanced 20-member sensitivity sampling for Step 07 robustness checks."""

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
EXPECTED_REGIONS: tuple[str, ...] = ("NEU", "WCE", "MED")
EXPECTED_PERIODS: tuple[tuple[str, str], ...] = (
	("P1", "2021-2040"),
	("P2", "2041-2060"),
	("P3", "2081-2100"),
)
EXPECTED_BASELINE_PERIOD = "1995-2014"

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
			"Step 07 requires exactly five expected models. "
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


def _validate_required_region_period_coverage(data: pd.DataFrame, *, context: str) -> None:
	region_observed = set(data["region"].unique().tolist())
	region_expected = set(EXPECTED_REGIONS)
	if region_observed != region_expected:
		raise ValueError(
			"Unexpected region coverage in Step 07 input. "
			f"Missing={sorted(region_expected - region_observed)}, "
			f"Extra={sorted(region_observed - region_expected)}"
		)

	period_observed = {
		(str(period_id), str(period))
		for period_id, period in data[["period_id", "period"]].drop_duplicates().itertuples(index=False)
	}
	period_expected = set(EXPECTED_PERIODS)
	if period_observed != period_expected:
		raise ValueError(
			"Unexpected period coverage in Step 07 input. "
			f"Missing={sorted(period_expected - period_observed)}, "
			f"Extra={sorted(period_observed - period_expected)}"
		)

	baseline_values = set(data["baseline_period"].astype(str).unique().tolist())
	if baseline_values != {EXPECTED_BASELINE_PERIOD}:
		raise ValueError(
			"Unexpected baseline_period values in Step 07 input. "
			f"Expected={[EXPECTED_BASELINE_PERIOD]}, Observed={sorted(baseline_values)}"
		)

	expected_pairs = pd.DataFrame(
		[
			{"region": region, "period_id": period_id, "period": period}
			for region in EXPECTED_REGIONS
			for period_id, period in EXPECTED_PERIODS
		]
	)
	keys = data[["model", "member"]].drop_duplicates().reset_index(drop=True)
	expected = keys.assign(_k=1).merge(expected_pairs.assign(_k=1), on="_k", how="inner").drop(columns="_k")
	observed = data[["model", "member", "region", "period_id", "period"]].drop_duplicates()

	missing = expected.merge(
		observed,
		on=["model", "member", "region", "period_id", "period"],
		how="left",
		indicator=True,
	)
	missing = missing.loc[missing["_merge"] == "left_only"].drop(columns="_merge")
	if not missing.empty:
		bad = missing.head(10).to_dict("records")
		raise ValueError(
			f"Missing model/member region-period rows for {context}. "
			"This usually indicates missing years or incomplete preprocessing. "
			f"Examples: {bad}"
		)


def _compute_metrics_from_sample(sampled_data: pd.DataFrame) -> pd.DataFrame:
	model_stats = (
		sampled_data.groupby(["model", "region", "period_id", "period"], as_index=False)
		.agg(
			baseline_period=("baseline_period", "first"),
			model_ensemble_mean_warming=("period_mean_jja_warming", "mean"),
			internal_variance_within_model=("period_mean_jja_warming", "var"),
		)
	)

	if model_stats["internal_variance_within_model"].isna().any():
		raise ValueError("NaN internal variance encountered in balanced 20-member sensitivity sample.")

	internal = (
		model_stats.groupby(["region", "period_id", "period", "baseline_period"], as_index=False)
		.agg(internal_variance=("internal_variance_within_model", "mean"))
	)

	model = (
		model_stats.groupby(["region", "period_id", "period", "baseline_period"], as_index=False)
		.agg(
			multimodel_mean_warming=("model_ensemble_mean_warming", "mean"),
			model_variance=("model_ensemble_mean_warming", "var"),
		)
	)

	merged = internal.merge(
		model,
		on=["region", "period_id", "period", "baseline_period"],
		how="inner",
		validate="one_to_one",
	)
	merged["total_variance"] = merged["internal_variance"] + merged["model_variance"]
	merged["internal_sd"] = merged["internal_variance"] ** 0.5
	merged["model_sd"] = merged["model_variance"] ** 0.5
	merged["total_sd"] = merged["total_variance"] ** 0.5
	merged["internal_contribution"] = merged["internal_variance"] / merged["total_variance"]
	merged["model_contribution"] = merged["model_variance"] / merged["total_variance"]
	merged["internal_snr"] = merged["multimodel_mean_warming"].abs() / merged["internal_sd"]
	merged["total_snr"] = merged["multimodel_mean_warming"].abs() / merged["total_sd"]

	return merged.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			"multimodel_mean_warming",
			"internal_sd",
			"model_sd",
			"total_sd",
			"internal_contribution",
			"model_contribution",
			"internal_snr",
			"total_snr",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)


def compute_balanced_20_member_metrics(
	period_mean_warming: pd.DataFrame,
	sample_size: int = 20,
	repeats: int = 100,
	random_seed: int = 43,
) -> pd.DataFrame:
	"""Sample 20 members per model without replacement and repeat sensitivity runs."""
	_require_columns(period_mean_warming, REQUIRED_PERIOD_MEAN_COLUMNS)
	frame = period_mean_warming.copy()

	if frame.empty:
		raise ValueError("Input period_mean_regional_jja_warming.csv is empty.")
	if repeats <= 0:
		raise ValueError("repeats must be > 0.")
	if sample_size <= 0:
		raise ValueError("sample_size must be > 0.")
	if frame.duplicated(subset=["model", "member", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/member/region/period_id in Step 07 input.")

	_validate_expected_models(frame)
	_validate_region_period_model_coverage(frame, context="balanced 20-member sensitivity")
	_validate_required_region_period_coverage(frame, context="balanced 20-member sensitivity")

	member_count = frame.groupby("model", as_index=False)["member"].nunique().rename(columns={"member": "member_count"})
	if (member_count["member_count"] < sample_size).any():
		bad = member_count.loc[member_count["member_count"] < sample_size].to_dict("records")
		raise ValueError(
			f"Each model must have at least {sample_size} members for balanced sensitivity. "
			f"Examples: {bad}"
		)

	model_frames = {model: frame.loc[frame["model"] == model].copy() for model in EXPECTED_MODELS}
	rng = np.random.default_rng(random_seed)

	sensitivity_tables: list[pd.DataFrame] = []
	for iteration in range(1, repeats + 1):
		sampled_parts: list[pd.DataFrame] = []
		for model in EXPECTED_MODELS:
			model_frame = model_frames[model]
			members = model_frame["member"].drop_duplicates().to_numpy()
			sampled_members = rng.choice(members, size=sample_size, replace=False)
			sampled_parts.append(model_frame.loc[model_frame["member"].isin(sampled_members)].copy())

		sampled_frame = pd.concat(sampled_parts, ignore_index=True)
		iteration_metrics = _compute_metrics_from_sample(sampled_frame)
		iteration_metrics.insert(0, "sensitivity_iteration", iteration)
		sensitivity_tables.append(iteration_metrics)

	return pd.concat(sensitivity_tables, ignore_index=True)
