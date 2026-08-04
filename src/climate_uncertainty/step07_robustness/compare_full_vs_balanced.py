"""Compare full-member results against balanced 20-member sensitivity for Step 07."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from climate_uncertainty.step07_robustness.balanced_20_sampling import (
	compute_balanced_20_member_metrics,
)
from climate_uncertainty.step07_robustness.bootstrap_metrics import (
	compute_bootstrap_confidence_intervals,
)
from climate_uncertainty.step07_robustness.hierarchical_bootstrap import (
	compute_hierarchical_bootstrap_metrics,
)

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

REQUIRED_BALANCED_ITERATION_COLUMNS: tuple[str, ...] = (
	"sensitivity_iteration",
	"region",
	"period_id",
	"period",
	"baseline_period",
	"internal_sd",
	"total_sd",
	"internal_contribution",
	"internal_snr",
	"total_snr",
)


@dataclass(frozen=True)
class Step07RobustnessResult:
	"""Execution summary for Step 07 robustness outputs."""

	bootstrap_output_path: Path
	balanced_output_path: Path
	bootstrap_rows: int
	balanced_rows: int


def _require_columns(data: pd.DataFrame, required: tuple[str, ...]) -> None:
	missing = [column for column in required if column not in data.columns]
	if missing:
		raise ValueError(f"Missing required column(s): {missing}")


def _require_files(files: dict[str, Path]) -> None:
	missing = [f"{name}: {path}" for name, path in files.items() if not path.exists()]
	if missing:
		raise FileNotFoundError(
			"Missing required Step 07 input file(s): " + "; ".join(missing)
		)


def summarize_full_vs_balanced(
	balanced_iteration_metrics: pd.DataFrame,
	uncertainty_decomposition: pd.DataFrame,
	signal_to_noise_ratios: pd.DataFrame,
) -> pd.DataFrame:
	"""Aggregate balanced sensitivity runs and compare with full-member diagnostics."""
	_require_columns(balanced_iteration_metrics, REQUIRED_BALANCED_ITERATION_COLUMNS)
	_require_columns(uncertainty_decomposition, REQUIRED_UNCERTAINTY_COLUMNS)
	_require_columns(signal_to_noise_ratios, REQUIRED_SNR_COLUMNS)

	balanced_mean = (
		balanced_iteration_metrics.groupby(
			["region", "period_id", "period", "baseline_period"],
			as_index=False,
		)
		.agg(
			balanced_internal_sd=("internal_sd", "mean"),
			balanced_total_sd=("total_sd", "mean"),
			balanced_internal_contribution=("internal_contribution", "mean"),
			balanced_total_snr=("total_snr", "mean"),
			balanced_internal_snr=("internal_snr", "mean"),
		)
	)

	full = uncertainty_decomposition.copy()
	full["full_internal_contribution"] = full["internal_variance"] / full["total_variance"]

	full = full.merge(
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
	).rename(
		columns={
			"internal_sd": "full_internal_sd",
			"total_sd": "full_total_sd",
			"total_snr": "full_total_snr",
			"internal_snr": "full_internal_snr",
		}
	)

	merged = full.merge(
		balanced_mean,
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
		],
	].sort_values(["region", "period_id"]).reset_index(drop=True)


def run_step07_robustness(
	project_root: Path,
	period_mean_input_path: Path | None = None,
	decomposition_input_path: Path | None = None,
	signal_to_noise_input_path: Path | None = None,
	threshold_input_path: Path | None = None,
	bootstrap_output_path: Path | None = None,
	balanced_output_path: Path | None = None,
	bootstrap_samples: int = 1000,
	balanced_repeats: int = 100,
	balanced_sample_size: int = 20,
	random_seed: int = 42,
) -> Step07RobustnessResult:
	"""Run Step 07: hierarchical bootstrap CI and balanced 20-member sensitivity."""
	root = project_root.resolve()

	period_mean_csv = (
		period_mean_input_path.resolve()
		if period_mean_input_path
		else root / "data" / "processed" / "period_mean_regional_jja_warming.csv"
	)
	decomposition_csv = (
		decomposition_input_path.resolve()
		if decomposition_input_path
		else root / "tables" / "core_results" / "uncertainty_decomposition.csv"
	)
	signal_to_noise_csv = (
		signal_to_noise_input_path.resolve()
		if signal_to_noise_input_path
		else root / "tables" / "diagnostics" / "signal_to_noise_ratios.csv"
	)
	threshold_csv = (
		threshold_input_path.resolve()
		if threshold_input_path
		else root / "tables" / "diagnostics" / "threshold_exceedance_probabilities.csv"
	)

	bootstrap_csv = (
		bootstrap_output_path.resolve()
		if bootstrap_output_path
		else root / "tables" / "robustness" / "bootstrap_confidence_intervals.csv"
	)
	balanced_csv = (
		balanced_output_path.resolve()
		if balanced_output_path
		else root / "tables" / "robustness" / "balanced_20_member_sensitivity.csv"
	)

	_require_files(
		{
			"period_mean_warming": period_mean_csv,
			"uncertainty_decomposition": decomposition_csv,
			"signal_to_noise_ratios": signal_to_noise_csv,
			"threshold_exceedance_probabilities": threshold_csv,
		}
	)

	period_mean_warming = pd.read_csv(period_mean_csv)
	uncertainty_decomposition = pd.read_csv(decomposition_csv)
	signal_to_noise_ratios = pd.read_csv(signal_to_noise_csv)
	threshold_exceedance_probabilities = pd.read_csv(threshold_csv)

	bootstrap_iteration_metrics = compute_hierarchical_bootstrap_metrics(
		period_mean_warming,
		bootstrap_samples=bootstrap_samples,
		thresholds_c=(2.0, 3.0),
		random_seed=random_seed,
	)
	bootstrap_ci = compute_bootstrap_confidence_intervals(
		bootstrap_iteration_metrics,
		uncertainty_decomposition,
		signal_to_noise_ratios,
		threshold_exceedance_probabilities,
	)

	balanced_iteration_metrics = compute_balanced_20_member_metrics(
		period_mean_warming,
		sample_size=balanced_sample_size,
		repeats=balanced_repeats,
		random_seed=random_seed + 1,
	)
	balanced_summary = summarize_full_vs_balanced(
		balanced_iteration_metrics,
		uncertainty_decomposition,
		signal_to_noise_ratios,
	)

	for output in (bootstrap_csv, balanced_csv):
		output.parent.mkdir(parents=True, exist_ok=True)

	bootstrap_ci.to_csv(bootstrap_csv, index=False)
	balanced_summary.to_csv(balanced_csv, index=False)

	return Step07RobustnessResult(
		bootstrap_output_path=bootstrap_csv,
		balanced_output_path=balanced_csv,
		bootstrap_rows=len(bootstrap_ci),
		balanced_rows=len(balanced_summary),
	)
