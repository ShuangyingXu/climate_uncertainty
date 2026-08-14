"""Step 09 report generation package."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from climate_uncertainty.step09_report.collect_figures import collect_figures
from climate_uncertainty.step09_report.collect_tables import ReportTables, collect_tables
from climate_uncertainty.step09_report.render_markdown import write_markdown_report
from climate_uncertainty.step09_report.render_quarto import write_quarto_report

DEFAULT_REFERENCES_BIB = """@misc{ipcc_ar6_wgi_ch4,
  title = {IPCC AR6 Working Group I Chapter 4: Future Global Climate: Scenario-Based Projections and Near-Term Information},
  author = {{Intergovernmental Panel on Climate Change}},
  year = {2021},
  note = {AR6 WGI Chapter 4}
}

@misc{ipcc_ar6_atlas,
  title = {IPCC AR6 Interactive Atlas},
  author = {{Intergovernmental Panel on Climate Change}},
  year = {2021},
  note = {Regional information and future time slices}
}
"""

PERIOD_ORDER: dict[str, int] = {"P1": 1, "P2": 2, "P3": 3}
MODEL_ORDER: dict[str, int] = {
	"ACCESS-ESM1-5": 1,
	"CanESM5": 2,
	"CESM2(CMIP6)": 3,
	"E3SMv2": 4,
	"MPI-ESM1-2-LR": 5,
}


@dataclass(frozen=True)
class Step09ReportResult:
	"""Execution summary for Step 09 report generation."""

	markdown_path: Path
	quarto_path: Path
	references_path: Path
	appendix_tables_path: Path
	report_output_dir: Path
	report_table_csv_count: int
	summary_rows: int
	threshold_rows: int
	figure_count: int


def _sort_region_period(data: pd.DataFrame) -> pd.DataFrame:
	frame = data.copy()
	frame["_period_order"] = frame["period_id"].map(PERIOD_ORDER)
	frame = frame.sort_values(["region", "_period_order"]).drop(columns=["_period_order"])
	return frame.reset_index(drop=True)


def _sort_model_region_period(data: pd.DataFrame) -> pd.DataFrame:
	frame = data.copy()
	frame["_period_order"] = frame["period_id"].map(PERIOD_ORDER)
	frame["_model_order"] = frame["model"].map(MODEL_ORDER)
	frame = frame.sort_values(["region", "_period_order", "_model_order"]).drop(
		columns=["_period_order", "_model_order"]
	)
	return frame.reset_index(drop=True)


def _rounded_frame(data: pd.DataFrame, *, digits: int = 3) -> pd.DataFrame:
	frame = data.copy()
	numeric_columns = frame.select_dtypes(include=["number"]).columns
	if len(numeric_columns) > 0:
		frame.loc[:, numeric_columns] = frame.loc[:, numeric_columns].round(digits)
	return frame


def ensure_references_bib(project_root: Path, output_path: Path | None = None) -> Path:
	"""Write default references.bib when missing or empty."""
	root = project_root.resolve()
	target = output_path.resolve() if output_path else root / "report" / "references.bib"

	target.parent.mkdir(parents=True, exist_ok=True)
	if target.exists() and target.read_text(encoding="utf-8").strip():
		return target

	target.write_text(DEFAULT_REFERENCES_BIB.strip() + "\n", encoding="utf-8")
	return target


def write_appendix_tables(
	project_root: Path,
	tables: ReportTables,
	output_path: Path | None = None,
) -> Path:
	"""Write report/appendix_tables.xlsx with core report tables as sheets."""
	root = project_root.resolve()
	target = output_path.resolve() if output_path else root / "report" / "appendix_tables.xlsx"

	target.parent.mkdir(parents=True, exist_ok=True)
	with pd.ExcelWriter(target) as writer:
		tables.model_forced_response.to_excel(writer, sheet_name="model_forced_response", index=False)
		tables.internal_variability.to_excel(writer, sheet_name="internal_variability", index=False)
		tables.model_uncertainty.to_excel(writer, sheet_name="model_uncertainty", index=False)
		tables.uncertainty_decomposition.to_excel(writer, sheet_name="uncertainty_decomposition", index=False)
		tables.contribution_percent.to_excel(writer, sheet_name="contribution_percent", index=False)
		tables.prediction_ranges.to_excel(writer, sheet_name="prediction_ranges", index=False)
		tables.signal_to_noise_ratios.to_excel(writer, sheet_name="signal_to_noise", index=False)
		tables.threshold_exceedance_probabilities.to_excel(
			writer,
			sheet_name="threshold_probability",
			index=False,
		)
		tables.regional_temporal_comparison_summary.to_excel(
			writer,
			sheet_name="regional_temporal_summary",
			index=False,
		)
		tables.bootstrap_confidence_intervals.to_excel(
			writer,
			sheet_name="bootstrap_ci",
			index=False,
		)
		tables.balanced_20_member_sensitivity.to_excel(
			writer,
			sheet_name="balanced20_sensitivity",
			index=False,
		)
	return target


def write_report_table_csvs(
	project_root: Path,
	tables: ReportTables,
	output_dir: Path | None = None,
) -> tuple[Path, int]:
	"""Write all report-displayed tables as CSV files under report/output."""
	root = project_root.resolve()
	target_dir = output_dir.resolve() if output_dir else root / "report" / "output"
	target_dir.mkdir(parents=True, exist_ok=True)

	member_counts = (
		tables.model_forced_response.loc[:, ["model", "member_count"]]
		.drop_duplicates()
		.sort_values("model")
		.rename(columns={"member_count": "Members used"})
		.reset_index(drop=True)
	)

	master_summary = _sort_region_period(tables.regional_temporal_comparison_summary).rename(
		columns={
			"multimodel_mean_warming": "Mean warming (°C)",
			"total_sd": "Total SD (°C)",
			"internal_contribution": "Internal contribution",
			"model_contribution": "Model contribution",
			"total_snr": "Total SNR",
			"probability_exceeding_2c": "P(ΔT > 2°C)",
			"probability_exceeding_3c": "P(ΔT > 3°C)",
		}
	)
	master_summary = master_summary[
		[
			"region",
			"period",
			"Mean warming (°C)",
			"Total SD (°C)",
			"Internal contribution",
			"Model contribution",
			"Total SNR",
			"P(ΔT > 2°C)",
			"P(ΔT > 3°C)",
		]
	]

	forced_response = _sort_model_region_period(tables.model_forced_response).rename(
		columns={
			"model_ensemble_mean_warming": "Model forced response (°C)",
			"multimodel_mean_warming": "Multi-model mean (°C)",
		}
	)
	forced_response = forced_response[
		[
			"model",
			"region",
			"period",
			"Model forced response (°C)",
			"Multi-model mean (°C)",
		]
	]

	uncertainty_magnitudes = _sort_region_period(tables.uncertainty_decomposition).rename(
		columns={
			"internal_variance": "Internal variance (°C²)",
			"internal_sd": "Internal SD (°C)",
			"model_variance": "Model variance (°C²)",
			"model_sd": "Model SD (°C)",
			"total_variance": "Total variance (°C²)",
			"total_sd": "Total SD (°C)",
		}
	)
	uncertainty_magnitudes = uncertainty_magnitudes[
		[
			"region",
			"period",
			"Internal variance (°C²)",
			"Internal SD (°C)",
			"Model variance (°C²)",
			"Model SD (°C)",
			"Total variance (°C²)",
			"Total SD (°C)",
		]
	]

	prediction_ranges = _sort_region_period(tables.prediction_ranges).rename(
		columns={
			"multimodel_mean_warming": "Mean warming (°C)",
			"quantile_05": "Q05 (°C)",
			"quantile_50": "Q50 (°C)",
			"quantile_95": "Q95 (°C)",
			"prediction_range_90_width": "90% width (°C)",
		}
	)
	prediction_ranges = prediction_ranges[
		[
			"region",
			"period",
			"Mean warming (°C)",
			"Q05 (°C)",
			"Q50 (°C)",
			"Q95 (°C)",
			"90% width (°C)",
		]
	]

	bootstrap_ci_width = (
		tables.bootstrap_confidence_intervals.assign(
			ci_width=lambda frame: frame["ci_upper"] - frame["ci_lower"]
		)
		.groupby("metric", as_index=False)
		.agg(mean_ci_width=("ci_width", "mean"))
		.sort_values("metric")
		.rename(columns={"metric": "Metric", "mean_ci_width": "Mean 95% CI width"})
		.reset_index(drop=True)
	)

	full_vs_balanced = _sort_region_period(tables.balanced_20_member_sensitivity).rename(
		columns={
			"full_total_sd": "Full total SD",
			"balanced_total_sd": "Balanced total SD",
			"full_total_snr": "Full total SNR",
			"balanced_total_snr": "Balanced total SNR",
		}
	)
	full_vs_balanced = full_vs_balanced[
		[
			"region",
			"period",
			"Full total SD",
			"Balanced total SD",
			"Full total SNR",
			"Balanced total SNR",
		]
	]

	file_map: dict[str, pd.DataFrame] = {
		"model_member_counts_used_by_this_run.csv": member_counts,
		"regional_temporal_master_summary.csv": _rounded_frame(master_summary),
		"model_specific_forced_responses.csv": _rounded_frame(forced_response),
		"internal_and_model_uncertainty_magnitudes.csv": _rounded_frame(uncertainty_magnitudes),
		"prediction_ranges.csv": _rounded_frame(prediction_ranges),
		"average_bootstrap_ci_width_by_metric.csv": _rounded_frame(bootstrap_ci_width),
		"full_vs_balanced_comparison_for_total_sd_and_total_snr.csv": _rounded_frame(
			full_vs_balanced
		),
	}

	for filename, frame in file_map.items():
		frame.to_csv(target_dir / filename, index=False, encoding="utf-8-sig")

	return target_dir, len(file_map)


def run_step09_report(
	project_root: Path,
	*,
	markdown_output_path: Path | None = None,
	quarto_output_path: Path | None = None,
	references_output_path: Path | None = None,
	appendix_tables_output_path: Path | None = None,
	report_output_dir: Path | None = None,
) -> Step09ReportResult:
	"""Run Step 09 report assembly from workflow-generated tables and figures."""
	root = project_root.resolve()
	tables = collect_tables(root)
	figures = collect_figures(root)
	references_path = ensure_references_bib(root, output_path=references_output_path)

	markdown_path = write_markdown_report(
		root,
		output_path=markdown_output_path,
		tables=tables,
		figures=figures,
	)
	quarto_path = write_quarto_report(
		root,
		output_path=quarto_output_path,
		tables=tables,
		figures=figures,
	)
	appendix_tables_path = write_appendix_tables(
		root,
		tables=tables,
		output_path=appendix_tables_output_path,
	)
	resolved_report_output_dir, report_table_csv_count = write_report_table_csvs(
		root,
		tables=tables,
		output_dir=report_output_dir,
	)

	return Step09ReportResult(
		markdown_path=markdown_path,
		quarto_path=quarto_path,
		references_path=references_path,
		appendix_tables_path=appendix_tables_path,
		report_output_dir=resolved_report_output_dir,
		report_table_csv_count=report_table_csv_count,
		summary_rows=len(tables.regional_temporal_comparison_summary),
		threshold_rows=len(tables.threshold_exceedance_probabilities),
		figure_count=len(figures.main) + len(figures.appendix),
	)


__all__ = [
	"Step09ReportResult",
	"ensure_references_bib",
	"write_appendix_tables",
	"write_report_table_csvs",
	"run_step09_report",
]
