"""Run Step 05 uncertainty decomposition and export outputs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from climate_uncertainty.step05_uncertainty_decomposition.contribution_rates import (
	compute_contribution_rates,
)
from climate_uncertainty.step05_uncertainty_decomposition.internal_variability import (
	compute_internal_variability,
)
from climate_uncertainty.step05_uncertainty_decomposition.model_uncertainty import (
	compute_model_uncertainty,
)
from climate_uncertainty.step05_uncertainty_decomposition.total_uncertainty import (
	compute_total_uncertainty,
)


@dataclass(frozen=True)
class UncertaintyDecompositionResult:
	"""Result summary for Step 05 outputs."""

	internal_variability_path: Path
	model_uncertainty_path: Path
	uncertainty_decomposition_path: Path
	contribution_percent_path: Path
	internal_rows: int
	model_rows: int
	decomposition_rows: int
	contribution_rows: int


def run_step05_uncertainty_decomposition(
	project_root: Path,
	period_mean_input_path: Path | None = None,
	forced_response_input_path: Path | None = None,
	internal_output_path: Path | None = None,
	model_output_path: Path | None = None,
	decomposition_output_path: Path | None = None,
	contribution_output_path: Path | None = None,
) -> UncertaintyDecompositionResult:
	"""Run Step 05 and write uncertainty decomposition tables."""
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

	internal_csv = (
		internal_output_path.resolve()
		if internal_output_path
		else root / "tables" / "core_results" / "internal_variability.csv"
	)
	model_csv = (
		model_output_path.resolve()
		if model_output_path
		else root / "tables" / "core_results" / "model_uncertainty.csv"
	)
	decomposition_csv = (
		decomposition_output_path.resolve()
		if decomposition_output_path
		else root / "tables" / "core_results" / "uncertainty_decomposition.csv"
	)
	contribution_csv = (
		contribution_output_path.resolve()
		if contribution_output_path
		else root / "tables" / "core_results" / "contribution_percent.csv"
	)

	period_mean_warming = pd.read_csv(period_mean_csv)
	forced_response = pd.read_csv(forced_response_csv)

	internal_variability = compute_internal_variability(period_mean_warming)
	model_uncertainty = compute_model_uncertainty(forced_response)
	total_uncertainty = compute_total_uncertainty(internal_variability, model_uncertainty)
	contribution = compute_contribution_rates(total_uncertainty)

	for output in (internal_csv, model_csv, decomposition_csv, contribution_csv):
		output.parent.mkdir(parents=True, exist_ok=True)

	internal_variability.to_csv(internal_csv, index=False)
	model_uncertainty.to_csv(model_csv, index=False)
	total_uncertainty.to_csv(decomposition_csv, index=False)
	contribution.to_csv(contribution_csv, index=False)

	return UncertaintyDecompositionResult(
		internal_variability_path=internal_csv,
		model_uncertainty_path=model_csv,
		uncertainty_decomposition_path=decomposition_csv,
		contribution_percent_path=contribution_csv,
		internal_rows=len(internal_variability),
		model_rows=len(model_uncertainty),
		decomposition_rows=len(total_uncertainty),
		contribution_rows=len(contribution),
	)
