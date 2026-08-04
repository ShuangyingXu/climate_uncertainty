"""Build Step 06 master summary table and export all diagnostics outputs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from climate_uncertainty.step06_projection_diagnostics.prediction_ranges import compute_prediction_ranges
from climate_uncertainty.step06_projection_diagnostics.signal_to_noise import (
	compute_signal_to_noise_ratios,
)
from climate_uncertainty.step06_projection_diagnostics.threshold_exceedance import (
	compute_threshold_exceedance_probabilities,
)

REQUIRED_UNCERTAINTY_COLUMNS: tuple[str, ...] = (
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


@dataclass(frozen=True)
class ProjectionDiagnosticsResult:
	"""Result summary for Step 06 outputs."""

	prediction_ranges_path: Path
	signal_to_noise_path: Path
	threshold_exceedance_path: Path
	master_summary_path: Path
	prediction_ranges_rows: int
	signal_to_noise_rows: int
	threshold_exceedance_rows: int
	master_summary_rows: int


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def _build_threshold_probability_wide(threshold_table: pd.DataFrame) -> pd.DataFrame:
	required_thresholds = {2.0, 3.0}
	observed_thresholds = set(threshold_table["threshold_c"].unique().tolist())
	missing_thresholds = sorted(required_thresholds - observed_thresholds)
	if missing_thresholds:
		raise ValueError(
			"Threshold table must include 2C and 3C probabilities for Step 06 summary. "
			f"Missing thresholds: {missing_thresholds}"
		)

	pivot = (
		threshold_table.pivot_table(
			index=["region", "period_id", "period", "baseline_period"],
			columns="threshold_c",
			values="exceedance_probability",
			aggfunc="first",
		)
		.rename(columns={2.0: "probability_exceeding_2c", 3.0: "probability_exceeding_3c"})
		.reset_index()
	)

	if pivot[["probability_exceeding_2c", "probability_exceeding_3c"]].isna().any().any():
		raise ValueError("Missing threshold exceedance probabilities after pivot to wide format.")

	return pivot


def compute_master_summary_table(
	uncertainty_decomposition: pd.DataFrame,
	signal_to_noise_ratios: pd.DataFrame,
	threshold_exceedance_probabilities: pd.DataFrame,
) -> pd.DataFrame:
	"""Assemble regional-temporal summary table required in workflow Section 12.3."""
	_require_columns(uncertainty_decomposition, REQUIRED_UNCERTAINTY_COLUMNS)
	_require_columns(signal_to_noise_ratios, REQUIRED_SNR_COLUMNS)
	_require_columns(threshold_exceedance_probabilities, REQUIRED_THRESHOLD_COLUMNS)

	uncertainty = uncertainty_decomposition.copy()
	snr = signal_to_noise_ratios.copy()
	threshold = threshold_exceedance_probabilities.copy()

	if uncertainty.empty:
		raise ValueError("Input uncertainty_decomposition.csv is empty.")
	if snr.empty:
		raise ValueError("Input signal_to_noise_ratios table is empty.")
	if threshold.empty:
		raise ValueError("Input threshold_exceedance_probabilities table is empty.")

	if uncertainty.duplicated(subset=["region", "period_id"]).any():
		raise ValueError("Duplicate uncertainty rows found for region/period_id.")
	if snr.duplicated(subset=["region", "period_id"]).any():
		raise ValueError("Duplicate SNR rows found for region/period_id.")

	if (uncertainty["total_variance"] <= 0.0).any():
		bad = uncertainty.loc[
			uncertainty["total_variance"] <= 0.0,
			["region", "period_id"],
		].head(5).to_dict("records")
		raise ValueError(f"total_variance must be > 0 for contribution rates. Examples: {bad}")

	uncertainty["internal_contribution"] = uncertainty["internal_variance"] / uncertainty["total_variance"]
	uncertainty["model_contribution"] = uncertainty["model_variance"] / uncertainty["total_variance"]

	threshold_wide = _build_threshold_probability_wide(threshold)

	merged = uncertainty.merge(
		snr.loc[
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

	if merged.empty:
		raise ValueError("Failed to build Step 06 master summary table after joins.")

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
			"probability_exceeding_2c",
			"probability_exceeding_3c",
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)


def run_step06_projection_diagnostics(
	project_root: Path,
	period_mean_input_path: Path | None = None,
	forced_response_input_path: Path | None = None,
	decomposition_input_path: Path | None = None,
	prediction_ranges_output_path: Path | None = None,
	signal_to_noise_output_path: Path | None = None,
	threshold_exceedance_output_path: Path | None = None,
	master_summary_output_path: Path | None = None,
) -> ProjectionDiagnosticsResult:
	"""Run Step 06 and export prediction ranges, SNR, threshold probabilities, and summary."""
	root = project_root.resolve()

	period_mean_csv = (
		period_mean_input_path.resolve()
		if period_mean_input_path
		else root / "data" / "processed" / "period_mean_regional_jja_warming.csv"
	)
	forced_response_csv = (
		forced_response_input_path.resolve()
		if forced_response_input_path
		else root / "tables" / "core_results" / "model_forced_response.csv"
	)
	decomposition_csv = (
		decomposition_input_path.resolve()
		if decomposition_input_path
		else root / "tables" / "core_results" / "uncertainty_decomposition.csv"
	)

	prediction_ranges_csv = (
		prediction_ranges_output_path.resolve()
		if prediction_ranges_output_path
		else root / "tables" / "diagnostics" / "prediction_ranges.csv"
	)
	signal_to_noise_csv = (
		signal_to_noise_output_path.resolve()
		if signal_to_noise_output_path
		else root / "tables" / "diagnostics" / "signal_to_noise_ratios.csv"
	)
	threshold_exceedance_csv = (
		threshold_exceedance_output_path.resolve()
		if threshold_exceedance_output_path
		else root / "tables" / "diagnostics" / "threshold_exceedance_probabilities.csv"
	)
	summary_csv = (
		master_summary_output_path.resolve()
		if master_summary_output_path
		else root / "tables" / "diagnostics" / "regional_temporal_comparison_summary.csv"
	)

	period_mean_warming = pd.read_csv(period_mean_csv)
	forced_response = pd.read_csv(forced_response_csv)
	uncertainty_decomposition = pd.read_csv(decomposition_csv)

	prediction_ranges = compute_prediction_ranges(period_mean_warming, forced_response)
	snr = compute_signal_to_noise_ratios(uncertainty_decomposition)
	threshold_probabilities = compute_threshold_exceedance_probabilities(
		period_mean_warming,
		uncertainty_decomposition,
	)
	master_summary = compute_master_summary_table(
		uncertainty_decomposition,
		snr,
		threshold_probabilities,
	)

	for output in (
		prediction_ranges_csv,
		signal_to_noise_csv,
		threshold_exceedance_csv,
		summary_csv,
	):
		output.parent.mkdir(parents=True, exist_ok=True)

	prediction_ranges.to_csv(prediction_ranges_csv, index=False)
	snr.to_csv(signal_to_noise_csv, index=False)
	threshold_probabilities.to_csv(threshold_exceedance_csv, index=False)
	master_summary.to_csv(summary_csv, index=False)

	return ProjectionDiagnosticsResult(
		prediction_ranges_path=prediction_ranges_csv,
		signal_to_noise_path=signal_to_noise_csv,
		threshold_exceedance_path=threshold_exceedance_csv,
		master_summary_path=summary_csv,
		prediction_ranges_rows=len(prediction_ranges),
		signal_to_noise_rows=len(snr),
		threshold_exceedance_rows=len(threshold_probabilities),
		master_summary_rows=len(master_summary),
	)
