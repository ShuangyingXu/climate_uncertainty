"""Run Step 04 forced-response computation and export CSV output."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from climate_uncertainty.step04_forced_response.model_ensemble_mean import compute_model_ensemble_mean
from climate_uncertainty.step04_forced_response.multimodel_mean import (
	EXPECTED_MODEL_COUNT,
	attach_multimodel_mean,
)


@dataclass(frozen=True)
class ForcedResponseResult:
	"""Result summary for Step 04 execution."""

	output_path: Path
	row_count: int
	model_count: int


def run_step04_forced_response(
	project_root: Path,
	input_path: Path | None = None,
	output_path: Path | None = None,
) -> ForcedResponseResult:
	"""Run Step 04 and write model_forced_response.csv."""
	root = project_root.resolve()
	input_csv = (
		input_path.resolve()
		if input_path
		else root / "data" / "processed" / "period_mean_regional_jja_warming.csv"
	)
	output_csv = (
		output_path.resolve()
		if output_path
		else root / "tables" / "core_results" / "model_forced_response.csv"
	)

	period_mean_warming = pd.read_csv(input_csv)
	if period_mean_warming.empty:
		raise ValueError("Step 04 input is empty: period_mean_regional_jja_warming.csv has no rows.")

	model_means = compute_model_ensemble_mean(period_mean_warming)
	forced_response = attach_multimodel_mean(model_means)

	model_count = int(forced_response["model"].nunique())
	if model_count != EXPECTED_MODEL_COUNT:
		raise ValueError(
			f"Step 04 requires M={EXPECTED_MODEL_COUNT}, but found {model_count} models in output."
		)

	output_csv.parent.mkdir(parents=True, exist_ok=True)
	forced_response.to_csv(output_csv, index=False)

	return ForcedResponseResult(
		output_path=output_csv,
		row_count=len(forced_response),
		model_count=model_count,
	)
