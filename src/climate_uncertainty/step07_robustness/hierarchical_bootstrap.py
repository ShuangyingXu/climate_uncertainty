"""Hierarchical bootstrap resampling for Step 07 robustness diagnostics."""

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


def _threshold_column_name(threshold: float) -> str:
	if float(threshold).is_integer():
		value = str(int(threshold))
	else:
		value = str(threshold).replace(".", "p")
	return f"exceedance_probability_{value}c"


def _sample_model_slot_rows(
	model_frame: pd.DataFrame,
	rng: np.random.Generator,
	slot_id: int,
	source_model: str,
) -> pd.DataFrame:
	members = model_frame["member"].drop_duplicates().to_numpy()
	if len(members) < 2:
		raise ValueError(f"Model {source_model} must have at least 2 members for bootstrap variance.")

	sampled_members = rng.choice(members, size=len(members), replace=True)
	sampled = model_frame.merge(
		pd.DataFrame({"member": sampled_members}),
		on="member",
		how="inner",
	)
	sampled = sampled.copy()
	sampled["model_slot_id"] = slot_id
	sampled["source_model"] = source_model
	return sampled


def _compute_iteration_metrics(sampled_rows: pd.DataFrame, thresholds_c: tuple[float, ...]) -> pd.DataFrame:
	slot_group_cols = [
		"model_slot_id",
		"source_model",
		"region",
		"period_id",
		"period",
		"baseline_period",
	]
	rp_cols = ["region", "period_id", "period", "baseline_period"]

	model_slot_stats = (
		sampled_rows.groupby(slot_group_cols, as_index=False)
		.agg(
			model_slot_mean_warming=("period_mean_jja_warming", "mean"),
			internal_variance_within_model=("period_mean_jja_warming", "var"),
		)
	)

	if model_slot_stats["internal_variance_within_model"].isna().any():
		raise ValueError("NaN internal variance encountered during bootstrap model-slot aggregation.")

	uncertainty = (
		model_slot_stats.groupby(rp_cols, as_index=False)
		.agg(
			multimodel_mean_warming=("model_slot_mean_warming", "mean"),
			internal_variance=("internal_variance_within_model", "mean"),
			model_variance=("model_slot_mean_warming", "var"),
		)
	)
	uncertainty["total_variance"] = uncertainty["internal_variance"] + uncertainty["model_variance"]
	uncertainty["internal_sd"] = uncertainty["internal_variance"] ** 0.5
	uncertainty["model_sd"] = uncertainty["model_variance"] ** 0.5
	uncertainty["total_sd"] = uncertainty["total_variance"] ** 0.5
	uncertainty["internal_contribution"] = uncertainty["internal_variance"] / uncertainty["total_variance"]
	uncertainty["model_contribution"] = uncertainty["model_variance"] / uncertainty["total_variance"]
	uncertainty["internal_snr"] = uncertainty["multimodel_mean_warming"].abs() / uncertainty["internal_sd"]
	uncertainty["total_snr"] = uncertainty["multimodel_mean_warming"].abs() / uncertainty["total_sd"]

	threshold_records: list[pd.DataFrame] = []
	for threshold in thresholds_c:
		temp = sampled_rows.copy()
		temp["threshold_c"] = float(threshold)
		temp["exceeds"] = temp["period_mean_jja_warming"] > float(threshold)
		model_slot_probability = (
			temp.groupby(slot_group_cols + ["threshold_c"], as_index=False)
			.agg(model_slot_exceedance_probability=("exceeds", "mean"))
		)
		equal_model_probability = (
			model_slot_probability.groupby(rp_cols + ["threshold_c"], as_index=False)
			.agg(exceedance_probability=("model_slot_exceedance_probability", "mean"))
		)
		threshold_records.append(equal_model_probability)

	threshold_probability = pd.concat(threshold_records, ignore_index=True)
	threshold_probability_wide = threshold_probability.pivot_table(
		index=rp_cols,
		columns="threshold_c",
		values="exceedance_probability",
		aggfunc="first",
	).reset_index()

	threshold_rename: dict[float, str] = {threshold: _threshold_column_name(threshold) for threshold in thresholds_c}
	threshold_probability_wide = threshold_probability_wide.rename(columns=threshold_rename)

	for threshold in thresholds_c:
		col = _threshold_column_name(threshold)
		if col not in threshold_probability_wide.columns:
			raise ValueError(f"Missing threshold probability column in bootstrap iteration: {col}")

	return uncertainty.merge(
		threshold_probability_wide,
		on=rp_cols,
		how="inner",
		validate="one_to_one",
	).sort_values(["region", "period_id"]).reset_index(drop=True)


def compute_hierarchical_bootstrap_metrics(
	period_mean_warming: pd.DataFrame,
	bootstrap_samples: int = 1000,
	thresholds_c: tuple[float, ...] = (2.0, 3.0),
	random_seed: int = 42,
) -> pd.DataFrame:
	"""Run hierarchical bootstrap: resample models then members within selected models."""
	_require_columns(period_mean_warming, REQUIRED_PERIOD_MEAN_COLUMNS)
	frame = period_mean_warming.copy()

	if frame.empty:
		raise ValueError("Input period_mean_regional_jja_warming.csv is empty.")
	if bootstrap_samples <= 0:
		raise ValueError("bootstrap_samples must be > 0.")
	if not thresholds_c:
		raise ValueError("At least one threshold is required for bootstrap metrics.")
	if frame.duplicated(subset=["model", "member", "region", "period_id"]).any():
		raise ValueError("Duplicate rows found for model/member/region/period_id in Step 07 input.")

	_validate_expected_models(frame)
	_validate_region_period_model_coverage(frame, context="hierarchical bootstrap")
	_validate_required_region_period_coverage(frame, context="hierarchical bootstrap")

	model_frames = {model: frame.loc[frame["model"] == model].copy() for model in EXPECTED_MODELS}
	rng = np.random.default_rng(random_seed)

	bootstrap_tables: list[pd.DataFrame] = []
	model_array = np.array(EXPECTED_MODELS)
	for iteration in range(1, bootstrap_samples + 1):
		sampled_model_slots = rng.choice(model_array, size=EXPECTED_MODEL_COUNT, replace=True)
		sampled_slot_tables: list[pd.DataFrame] = []
		for slot_id, source_model in enumerate(sampled_model_slots):
			sampled_slot_tables.append(
				_sample_model_slot_rows(
					model_frames[source_model],
					rng,
					slot_id=slot_id,
					source_model=source_model,
				)
			)

		sampled_rows = pd.concat(sampled_slot_tables, ignore_index=True)
		iteration_metrics = _compute_iteration_metrics(sampled_rows, thresholds_c=thresholds_c)
		iteration_metrics.insert(0, "bootstrap_iteration", iteration)
		bootstrap_tables.append(iteration_metrics)

	return pd.concat(bootstrap_tables, ignore_index=True)
