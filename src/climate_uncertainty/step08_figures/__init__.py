"""Step 08 figure generation package."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from climate_uncertainty.step08_figures import (
	fig01_region_map,
	fig02_warming_timeseries,
	fig02b_warming_annual_timeseries,
	fig03_forced_response,
	fig04_internal_variability,
	fig05_model_uncertainty,
	fig06_uncertainty_contribution,
	fig07_total_uncertainty_heatmap,
	fig08_prediction_ranges,
	fig09_total_snr,
	fig10_internal_snr,
	fig11_threshold_probability,
	fig12_internal_sd_comparison,
	fig12b_model_sd_comparison,
	fig13_total_sd_comparison,
	fig14_internal_contribution,
	fig15_snr_threshold_comparison,
	fig16_bootstrap_uncertainty_ci,
	fig17_bootstrap_diagnostics_ci,
	fig18_balanced20_sensitivity,
)
from climate_uncertainty.step08_figures.common import load_step08_inputs
from climate_uncertainty.step08_figures.figure_style import apply_figure_style


@dataclass(frozen=True)
class Step08FiguresResult:
	"""Execution summary for Step 08 figure generation."""

	output_main_dir: Path
	output_appendix_dir: Path
	generated_files: tuple[Path, ...]


def run_step08_figures(
	project_root: Path,
	output_main_dir: Path | None = None,
	output_appendix_dir: Path | None = None,
) -> Step08FiguresResult:
	"""Run Step 08 figure generation with workflow-compliant outputs."""
	root = project_root.resolve()
	main_dir = (
		output_main_dir.resolve()
		if output_main_dir is not None
		else root / "figures" / "main"
	)
	appendix_dir = (
		output_appendix_dir.resolve()
		if output_appendix_dir is not None
		else root / "figures" / "appendix"
	)

	inputs = load_step08_inputs(root)
	apply_figure_style()

	outputs = (
		fig01_region_map.generate(inputs, main_dir / "fig01_study_region_map.svg"),
		fig02_warming_timeseries.generate(
			inputs, main_dir / "fig02_regional_jja_warming_timeseries.svg"
		),
		fig02b_warming_annual_timeseries.generate(
			inputs, main_dir / "fig02b_regional_jja_warming_annual_timeseries.svg"
		),
		fig03_forced_response.generate(inputs, main_dir / "fig03_model_forced_response.svg"),
		fig04_internal_variability.generate(
			inputs, main_dir / "fig04_internal_variability.svg"
		),
		fig05_model_uncertainty.generate(inputs, main_dir / "fig05_model_uncertainty.svg"),
		fig06_uncertainty_contribution.generate(
			inputs, main_dir / "fig06_uncertainty_decomposition.svg"
		),
		fig07_total_uncertainty_heatmap.generate(
			inputs, main_dir / "fig07_total_uncertainty_heatmap.svg"
		),
		fig08_prediction_ranges.generate(
			inputs, main_dir / "fig08_warming_distribution_prediction_ranges.svg"
		),
		fig09_total_snr.generate(inputs, main_dir / "fig09_total_snr.svg"),
		fig10_internal_snr.generate(inputs, main_dir / "fig10_internal_snr.svg"),
		fig11_threshold_probability.generate(
			inputs, main_dir / "fig11_threshold_exceedance_probability.svg"
		),
		fig12_internal_sd_comparison.generate(
			inputs, main_dir / "fig12_regional_temporal_internal_sd.svg"
		),
		fig12b_model_sd_comparison.generate(
			inputs, main_dir / "fig12b_regional_temporal_model_sd.svg"
		),
		fig13_total_sd_comparison.generate(
			inputs, main_dir / "fig13_regional_temporal_total_sd.svg"
		),
		fig14_internal_contribution.generate(
			inputs, main_dir / "fig14_regional_temporal_internal_contribution.svg"
		),
		fig15_snr_threshold_comparison.generate_15a(
			inputs, main_dir / "fig15a_threshold_centered_snr_exceedance_probability.svg"
		),
		fig15_snr_threshold_comparison.generate_15b(
			inputs, main_dir / "fig15b_mid_century_warming_distribution_thresholds.svg"
		),
		fig16_bootstrap_uncertainty_ci.generate(
			inputs, appendix_dir / "fig16_bootstrap_ci_uncertainty_metrics.svg"
		),
		fig17_bootstrap_diagnostics_ci.generate(
			inputs, appendix_dir / "fig17_bootstrap_ci_snr_threshold_probability.svg"
		),
		fig18_balanced20_sensitivity.generate(
			inputs, appendix_dir / "fig18_balanced_20_member_sensitivity.svg"
		),
	)

	return Step08FiguresResult(
		output_main_dir=main_dir,
		output_appendix_dir=appendix_dir,
		generated_files=outputs,
	)


__all__ = ["Step08FiguresResult", "run_step08_figures"]

