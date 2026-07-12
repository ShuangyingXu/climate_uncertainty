"""Bootstrap metric post-processing for Step 07 robustness outputs."""

from __future__ import annotations

import pandas as pd

BOOTSTRAP_METRIC_COLUMNS: tuple[str, ...] = (
	"internal_sd",
	"total_sd",
	"internal_contribution",
	"model_contribution",
	"internal_snr",
	"total_snr",
	"exceedance_probability_2c",
	"exceedance_probability_3c",
)

REQUIRED_BOOTSTRAP_COLUMNS: tuple[str, ...] = (
	"bootstrap_iteration",
	"region",
	"period_id",
	"period",
	"baseline_period",
) + BOOTSTRAP_METRIC_COLUMNS

REQUIRED_UNCERTAINTY_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"internal_variance",
	"model_variance",
	"total_variance",
	"internal_sd",
	"total_sd",
)

REQUIRED_SNR_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"internal_snr",
	"total_snr",
)

REQUIRED_THRESHOLD_COLUMNS: tuple[str, ...] = (
	"region",
	"period_id",
	"period",
	"baseline_period",
	"threshold_c",
	"exceedance_probability",
)


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def _threshold_column_name(threshold: float) -> str:
	if float(threshold).is_integer():
		value = str(int(threshold))
	else:
		value = str(threshold).replace(".", "p")
	return f"exceedance_probability_{value}c"


def _prepare_threshold_estimates(threshold_table: pd.DataFrame) -> pd.DataFrame:
	required_thresholds = (2.0, 3.0)
	observed = set(threshold_table["threshold_c"].unique().tolist())
	missing = sorted(set(required_thresholds) - observed)
	if missing:
		raise ValueError(f"Threshold table missing required thresholds for Step 07: {missing}")

	wide = threshold_table.pivot_table(
		index=["region", "period_id", "period", "baseline_period"],
		columns="threshold_c",
		values="exceedance_probability",
		aggfunc="first",
	).reset_index()

	rename_map = {threshold: _threshold_column_name(threshold) for threshold in required_thresholds}
	wide = wide.rename(columns=rename_map)
	for threshold in required_thresholds:
		col = _threshold_column_name(threshold)
		if col not in wide.columns:
			raise ValueError(f"Missing threshold estimate column after pivot: {col}")
	return wide


def _build_full_estimate_table(
	uncertainty_decomposition: pd.DataFrame,
	signal_to_noise_ratios: pd.DataFrame,
	threshold_exceedance_probabilities: pd.DataFrame,
) -> pd.DataFrame:
	_require_columns(uncertainty_decomposition, REQUIRED_UNCERTAINTY_COLUMNS)
	_require_columns(signal_to_noise_ratios, REQUIRED_SNR_COLUMNS)
	_require_columns(threshold_exceedance_probabilities, REQUIRED_THRESHOLD_COLUMNS)

	uncertainty = uncertainty_decomposition.copy()
	uncertainty["internal_contribution"] = uncertainty["internal_variance"] / uncertainty["total_variance"]
	uncertainty["model_contribution"] = uncertainty["model_variance"] / uncertainty["total_variance"]

	threshold_wide = _prepare_threshold_estimates(threshold_exceedance_probabilities)

	merged = uncertainty.merge(
		signal_to_noise_ratios.loc[
			:,
			[
				"region",
				"period_id",
				"period",
				"baseline_period",
				"internal_snr",
				"total_snr",
			],
		],
		on=["region", "period_id", "period", "baseline_period"],
		how="inner",
		validate="one_to_one",
	).merge(
		threshold_wide,
		on=["region", "period_id", "period", "baseline_period"],
		how="inner",
		validate="one_to_one",
	)

	return merged.loc[
		:,
		[
			"region",
			"period_id",
			"period",
			"baseline_period",
			*BOOTSTRAP_METRIC_COLUMNS,
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)


def compute_bootstrap_confidence_intervals(
	bootstrap_iteration_metrics: pd.DataFrame,
	uncertainty_decomposition: pd.DataFrame,
	signal_to_noise_ratios: pd.DataFrame,
	threshold_exceedance_probabilities: pd.DataFrame,
	ci_level: float = 0.95,
) -> pd.DataFrame:
	"""Compute bootstrap confidence intervals around full-data point estimates."""
	_require_columns(bootstrap_iteration_metrics, REQUIRED_BOOTSTRAP_COLUMNS)

	if bootstrap_iteration_metrics.empty:
		raise ValueError("Bootstrap metrics table is empty.")
	if not (0.0 < ci_level < 1.0):
		raise ValueError("ci_level must be between 0 and 1.")

	estimate_table = _build_full_estimate_table(
		uncertainty_decomposition,
		signal_to_noise_ratios,
		threshold_exceedance_probabilities,
	)

	lower_q = (1.0 - ci_level) / 2.0
	upper_q = 1.0 - lower_q

	key_cols = ["region", "period_id", "period", "baseline_period"]
	ci_tables: list[pd.DataFrame] = []
	for metric in BOOTSTRAP_METRIC_COLUMNS:
		ci_lower = (
			bootstrap_iteration_metrics.groupby(key_cols)[metric]
			.quantile(lower_q)
			.rename("ci_lower")
			.reset_index()
		)
		ci_upper = (
			bootstrap_iteration_metrics.groupby(key_cols)[metric]
			.quantile(upper_q)
			.rename("ci_upper")
			.reset_index()
		)
		ci = ci_lower.merge(ci_upper, on=key_cols, how="inner", validate="one_to_one")

		estimate = estimate_table.loc[:, key_cols + [metric]].rename(columns={metric: "estimate"})
		merged = estimate.merge(ci, on=key_cols, how="inner", validate="one_to_one")
		merged["metric"] = metric
		ci_tables.append(
			merged.loc[:, key_cols + ["metric", "estimate", "ci_lower", "ci_upper"]]
		)

	return pd.concat(ci_tables, ignore_index=True).sort_values(
		["region", "period_id", "metric"]
	).reset_index(drop=True)
