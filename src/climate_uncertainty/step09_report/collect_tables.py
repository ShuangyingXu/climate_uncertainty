"""Collect Step 09 report tables with strict workflow-aligned validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

EXPECTED_MODELS: tuple[str, ...] = (
	"ACCESS-ESM1-5",
	"CanESM5",
	"CESM2(CMIP6)",
	"E3SMv2",
	"MPI-ESM1-2-LR",
)
EXPECTED_REGIONS: tuple[str, ...] = ("NEU", "WCE", "MED")
EXPECTED_PERIODS: tuple[tuple[str, str], ...] = (
	("P1", "2021-2040"),
	("P2", "2041-2060"),
	("P3", "2081-2100"),
)
EXPECTED_BASELINE_PERIOD = "1995-2014"
EXPECTED_THRESHOLDS_C: tuple[float, ...] = (2.0, 3.0)
EXPECTED_YEARS_REQUIRED = "1995--2100"
EXPECTED_YEAR_MIN = 1995
EXPECTED_YEAR_MAX = 2100

INVENTORY_REQUIRED_COLUMNS: tuple[str, ...] = (
	"model",
	"scenario",
	"variable",
	"members_used",
	"years_required",
	"file_status",
)

ANOMALY_REQUIRED_COLUMNS: tuple[str, ...] = (
	"model",
	"member",
	"year",
	"region",
	"baseline_period",
	"jja_temperature_anomaly",
)

TABLE_RELATIVE_PATHS: dict[str, str] = {
	"model_forced_response": "tables/core_results/model_forced_response.csv",
	"internal_variability": "tables/core_results/internal_variability.csv",
	"model_uncertainty": "tables/core_results/model_uncertainty.csv",
	"uncertainty_decomposition": "tables/core_results/uncertainty_decomposition.csv",
	"contribution_percent": "tables/core_results/contribution_percent.csv",
	"prediction_ranges": "tables/diagnostics/prediction_ranges.csv",
	"signal_to_noise_ratios": "tables/diagnostics/signal_to_noise_ratios.csv",
	"threshold_exceedance_probabilities": (
		"tables/diagnostics/threshold_exceedance_probabilities.csv"
	),
	"regional_temporal_comparison_summary": (
		"tables/diagnostics/regional_temporal_comparison_summary.csv"
	),
	"bootstrap_confidence_intervals": "tables/robustness/bootstrap_confidence_intervals.csv",
	"balanced_20_member_sensitivity": "tables/robustness/balanced_20_member_sensitivity.csv",
}

REQUIRED_COLUMNS: dict[str, tuple[str, ...]] = {
	"model_forced_response": (
		"model",
		"region",
		"period_id",
		"period",
		"baseline_period",
		"member_count",
		"model_ensemble_mean_warming",
		"multimodel_mean_warming",
	),
	"internal_variability": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"internal_variance",
		"internal_sd",
	),
	"model_uncertainty": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"multimodel_mean_warming",
		"model_variance",
		"model_sd",
	),
	"uncertainty_decomposition": (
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
	),
	"contribution_percent": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"internal_contribution",
		"model_contribution",
		"internal_contribution_percent",
		"model_contribution_percent",
	),
	"prediction_ranges": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"multimodel_mean_warming",
		"quantile_05",
		"quantile_50",
		"quantile_95",
		"prediction_range_90_width",
	),
	"signal_to_noise_ratios": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"multimodel_mean_warming",
		"internal_sd",
		"total_sd",
		"internal_snr",
		"total_snr",
	),
	"threshold_exceedance_probabilities": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"threshold_c",
		"exceedance_probability",
		"multimodel_mean_warming",
		"total_sd",
		"total_snr",
	),
	"regional_temporal_comparison_summary": (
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
		"probability_exceeding_2c",
		"probability_exceeding_3c",
	),
	"bootstrap_confidence_intervals": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"metric",
		"estimate",
		"ci_lower",
		"ci_upper",
	),
	"balanced_20_member_sensitivity": (
		"region",
		"period_id",
		"period",
		"baseline_period",
		"full_internal_sd",
		"balanced_internal_sd",
		"full_total_sd",
		"balanced_total_sd",
		"full_internal_contribution",
		"balanced_internal_contribution",
		"full_total_snr",
		"balanced_total_snr",
		"full_internal_snr",
		"balanced_internal_snr",
	),
}


@dataclass(frozen=True)
class ReportTables:
	"""Container for all Step 09 input tables required by the report renderer."""

	model_forced_response: pd.DataFrame
	internal_variability: pd.DataFrame
	model_uncertainty: pd.DataFrame
	uncertainty_decomposition: pd.DataFrame
	contribution_percent: pd.DataFrame
	prediction_ranges: pd.DataFrame
	signal_to_noise_ratios: pd.DataFrame
	threshold_exceedance_probabilities: pd.DataFrame
	regional_temporal_comparison_summary: pd.DataFrame
	bootstrap_confidence_intervals: pd.DataFrame
	balanced_20_member_sensitivity: pd.DataFrame


def _require_files(paths: dict[str, Path]) -> None:
	missing = [f"{name}: {path}" for name, path in paths.items() if not path.exists()]
	if missing:
		raise FileNotFoundError(
			"Missing required Step 09 report input file(s): " + "; ".join(missing)
		)


def _require_columns(data: pd.DataFrame, required_columns: tuple[str, ...], *, name: str) -> None:
	missing = [column for column in required_columns if column not in data.columns]
	if missing:
		raise ValueError(f"{name} missing required column(s): {missing}")


def _read_and_validate_table(name: str, path: Path) -> pd.DataFrame:
	frame = pd.read_csv(path)
	if frame.empty:
		raise ValueError(f"{name} is empty: {path}")
	_require_columns(frame, REQUIRED_COLUMNS[name], name=name)
	return frame


def _validate_region_period_coverage(data: pd.DataFrame, *, name: str) -> None:
	observed_regions = set(data["region"].astype(str).unique().tolist())
	expected_regions = set(EXPECTED_REGIONS)
	if observed_regions != expected_regions:
		raise ValueError(
			f"{name} region coverage mismatch. "
			f"Missing={sorted(expected_regions - observed_regions)}, "
			f"Extra={sorted(observed_regions - expected_regions)}"
		)

	observed_periods = {
		(str(period_id), str(period))
		for period_id, period in data[["period_id", "period"]].drop_duplicates().itertuples(index=False)
	}
	expected_periods = set(EXPECTED_PERIODS)
	if observed_periods != expected_periods:
		raise ValueError(
			f"{name} period coverage mismatch. "
			f"Missing={sorted(expected_periods - observed_periods)}, "
			f"Extra={sorted(observed_periods - expected_periods)}"
		)

	baseline_values = set(data["baseline_period"].astype(str).unique().tolist())
	if baseline_values != {EXPECTED_BASELINE_PERIOD}:
		raise ValueError(
			f"{name} baseline_period mismatch. "
			f"Expected={[EXPECTED_BASELINE_PERIOD]}, Observed={sorted(baseline_values)}"
		)

	expected_grid = {
		(region, period_id)
		for region in EXPECTED_REGIONS
		for period_id, _ in EXPECTED_PERIODS
	}
	observed_grid = {
		(str(region), str(period_id))
		for region, period_id in data[["region", "period_id"]].drop_duplicates().itertuples(index=False)
	}
	if observed_grid != expected_grid:
		raise ValueError(
			f"{name} region-period grid mismatch. "
			f"Missing={sorted(expected_grid - observed_grid)}, "
			f"Extra={sorted(observed_grid - expected_grid)}"
		)


def _validate_model_forced_response(data: pd.DataFrame) -> None:
	name = "model_forced_response"
	_validate_region_period_coverage(data, name=name)

	observed_models = set(data["model"].astype(str).unique().tolist())
	expected_models = set(EXPECTED_MODELS)
	if observed_models != expected_models:
		raise ValueError(
			f"{name} model coverage mismatch. "
			f"Missing={sorted(expected_models - observed_models)}, "
			f"Extra={sorted(observed_models - expected_models)}"
		)

	if data.duplicated(subset=["model", "region", "period_id"]).any():
		raise ValueError("model_forced_response contains duplicate model/region/period_id rows.")

	member_counts = data[["model", "member_count"]].drop_duplicates()
	member_counts["member_count"] = pd.to_numeric(member_counts["member_count"], errors="coerce")
	if member_counts["member_count"].isna().any():
		bad = member_counts.loc[member_counts["member_count"].isna()].to_dict("records")
		raise ValueError(f"model_forced_response has invalid member_count values. Examples: {bad}")
	if (member_counts["member_count"] <= 0).any():
		bad = member_counts.loc[member_counts["member_count"] <= 0].to_dict("records")
		raise ValueError(f"model_forced_response has non-positive member_count values. Examples: {bad}")
	if ((member_counts["member_count"] % 1) != 0).any():
		bad = member_counts.loc[(member_counts["member_count"] % 1) != 0].to_dict("records")
		raise ValueError(f"model_forced_response member_count must be integer-valued. Examples: {bad}")

	expected_model_grid = {
		(model, region, period_id)
		for model in EXPECTED_MODELS
		for region in EXPECTED_REGIONS
		for period_id, _ in EXPECTED_PERIODS
	}
	observed_model_grid = {
		(str(model), str(region), str(period_id))
		for model, region, period_id in data[["model", "region", "period_id"]]
		.drop_duplicates()
		.itertuples(index=False)
	}
	missing = sorted(expected_model_grid - observed_model_grid)
	if missing:
		raise ValueError(f"model_forced_response missing required model-region-period rows: {missing[:10]}")


def _validate_threshold_probabilities(data: pd.DataFrame) -> None:
	name = "threshold_exceedance_probabilities"
	_validate_region_period_coverage(data, name=name)

	observed_thresholds = set(pd.to_numeric(data["threshold_c"], errors="coerce").dropna().tolist())
	expected_thresholds = set(EXPECTED_THRESHOLDS_C)
	if observed_thresholds != expected_thresholds:
		raise ValueError(
			f"{name} threshold coverage mismatch. "
			f"Missing={sorted(expected_thresholds - observed_thresholds)}, "
			f"Extra={sorted(observed_thresholds - expected_thresholds)}"
		)

	if data.duplicated(subset=["region", "period_id", "threshold_c"]).any():
		raise ValueError("threshold_exceedance_probabilities contains duplicate region/period/threshold rows.")

	coverage = (
		data.groupby(["region", "period_id"], as_index=False)["threshold_c"]
		.nunique()
		.rename(columns={"threshold_c": "threshold_count"})
	)
	if (coverage["threshold_count"] != len(EXPECTED_THRESHOLDS_C)).any():
		bad = coverage.loc[coverage["threshold_count"] != len(EXPECTED_THRESHOLDS_C)].to_dict("records")
		raise ValueError(
			"Each region/period in threshold_exceedance_probabilities must include both 2C and 3C thresholds. "
			f"Examples: {bad}"
		)


def _validate_inventory_and_years(project_root: Path, model_forced_response: pd.DataFrame) -> None:
	inventory_path = project_root / "metadata" / "raw_data_inventory.csv"
	anomaly_path = project_root / "data" / "processed" / "annual_regional_jja_anomalies.csv"
	if not inventory_path.exists():
		raise FileNotFoundError(f"Missing required variable inventory file: {inventory_path}")
	if not anomaly_path.exists():
		raise FileNotFoundError(f"Missing required annual anomaly file: {anomaly_path}")

	inventory = pd.read_csv(inventory_path)
	if inventory.empty:
		raise ValueError("metadata/raw_data_inventory.csv is empty.")
	_require_columns(inventory, INVENTORY_REQUIRED_COLUMNS, name="raw_data_inventory")

	observed_models = set(inventory["model"].astype(str).unique().tolist())
	expected_models = set(EXPECTED_MODELS)
	if observed_models != expected_models:
		raise ValueError(
			"raw_data_inventory model coverage mismatch. "
			f"Missing={sorted(expected_models - observed_models)}, "
			f"Extra={sorted(observed_models - expected_models)}"
		)

	variables = set(inventory["variable"].astype(str).unique().tolist())
	if variables != {"tas"}:
		raise ValueError(f"raw_data_inventory variable mismatch. Expected=['tas'], Observed={sorted(variables)}")

	years_required = set(inventory["years_required"].astype(str).unique().tolist())
	if years_required != {EXPECTED_YEARS_REQUIRED}:
		raise ValueError(
			f"raw_data_inventory years_required mismatch. Expected={[EXPECTED_YEARS_REQUIRED]}, "
			f"Observed={sorted(years_required)}"
		)

	status = inventory["file_status"].astype(str).str.lower()
	if not status.eq("ok").all():
		bad = inventory.loc[~status.eq("ok"), ["model", "file_status"]].to_dict("records")
		raise ValueError(f"raw_data_inventory reports non-ok file_status rows: {bad}")

	mf_counts = (
		model_forced_response.loc[:, ["model", "member_count"]]
		.drop_duplicates()
		.set_index("model")
		["member_count"]
		.astype(int)
	)
	inv_counts = inventory.set_index("model")["members_used"].astype(int)
	mismatch = [
		model
		for model in EXPECTED_MODELS
		if model not in mf_counts.index or model not in inv_counts.index or int(mf_counts[model]) != int(inv_counts[model])
	]
	if mismatch:
		raise ValueError(f"Model member-count mismatch between Step 05 outputs and raw inventory: {mismatch}")

	anomalies = pd.read_csv(anomaly_path)
	if anomalies.empty:
		raise ValueError("data/processed/annual_regional_jja_anomalies.csv is empty.")
	_require_columns(anomalies, ANOMALY_REQUIRED_COLUMNS, name="annual_regional_jja_anomalies")

	region_values = set(anomalies["region"].astype(str).unique().tolist())
	if region_values != set(EXPECTED_REGIONS):
		raise ValueError(
			"annual_regional_jja_anomalies region coverage mismatch. "
			f"Missing={sorted(set(EXPECTED_REGIONS) - region_values)}, "
			f"Extra={sorted(region_values - set(EXPECTED_REGIONS))}"
		)

	baseline_values = set(anomalies["baseline_period"].astype(str).unique().tolist())
	if baseline_values != {EXPECTED_BASELINE_PERIOD}:
		raise ValueError(
			"annual_regional_jja_anomalies baseline_period mismatch. "
			f"Expected={[EXPECTED_BASELINE_PERIOD]}, Observed={sorted(baseline_values)}"
		)

	years = pd.to_numeric(anomalies["year"], errors="coerce")
	if years.isna().any():
		raise ValueError("annual_regional_jja_anomalies contains non-numeric year values.")
	if int(years.min()) != EXPECTED_YEAR_MIN or int(years.max()) != EXPECTED_YEAR_MAX:
		raise ValueError(
			"annual_regional_jja_anomalies year-range mismatch. "
			f"Expected=[{EXPECTED_YEAR_MIN}, {EXPECTED_YEAR_MAX}], "
			f"Observed=[{int(years.min())}, {int(years.max())}]"
		)

	expected_year_count = EXPECTED_YEAR_MAX - EXPECTED_YEAR_MIN + 1
	coverage = (
		anomalies.groupby(["model", "member", "region"], as_index=False)["year"]
		.agg(min_year="min", max_year="max", n_years="nunique")
	)
	bad = coverage.loc[
		(coverage["min_year"] != EXPECTED_YEAR_MIN)
		| (coverage["max_year"] != EXPECTED_YEAR_MAX)
		| (coverage["n_years"] != expected_year_count)
	]
	if not bad.empty:
		raise ValueError(
			"annual_regional_jja_anomalies has missing years for model/member/region rows. "
			f"Examples: {bad.head(10).to_dict('records')}"
		)


def collect_tables(project_root: Path) -> ReportTables:
	"""Load all workflow-required Step 09 report tables from prior steps."""
	root = project_root.resolve()

	paths = {
		name: root / relative_path
		for name, relative_path in TABLE_RELATIVE_PATHS.items()
	}
	_require_files(paths)

	tables = {
		name: _read_and_validate_table(name, path)
		for name, path in paths.items()
	}

	_validate_model_forced_response(tables["model_forced_response"])
	for name in (
		"internal_variability",
		"model_uncertainty",
		"uncertainty_decomposition",
		"contribution_percent",
		"prediction_ranges",
		"signal_to_noise_ratios",
		"regional_temporal_comparison_summary",
		"balanced_20_member_sensitivity",
	):
		_validate_region_period_coverage(tables[name], name=name)
	_validate_threshold_probabilities(tables["threshold_exceedance_probabilities"])
	_validate_inventory_and_years(root, tables["model_forced_response"])

	return ReportTables(
		model_forced_response=tables["model_forced_response"],
		internal_variability=tables["internal_variability"],
		model_uncertainty=tables["model_uncertainty"],
		uncertainty_decomposition=tables["uncertainty_decomposition"],
		contribution_percent=tables["contribution_percent"],
		prediction_ranges=tables["prediction_ranges"],
		signal_to_noise_ratios=tables["signal_to_noise_ratios"],
		threshold_exceedance_probabilities=tables[
			"threshold_exceedance_probabilities"
		],
		regional_temporal_comparison_summary=tables[
			"regional_temporal_comparison_summary"
		],
		bootstrap_confidence_intervals=tables["bootstrap_confidence_intervals"],
		balanced_20_member_sensitivity=tables["balanced_20_member_sensitivity"],
	)


__all__ = ["ReportTables", "collect_tables"]
