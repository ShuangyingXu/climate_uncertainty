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


@dataclass(frozen=True)
class Step09ReportResult:
	"""Execution summary for Step 09 report generation."""

	markdown_path: Path
	quarto_path: Path
	references_path: Path
	appendix_tables_path: Path
	summary_rows: int
	threshold_rows: int
	figure_count: int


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


def run_step09_report(
	project_root: Path,
	*,
	markdown_output_path: Path | None = None,
	quarto_output_path: Path | None = None,
	references_output_path: Path | None = None,
	appendix_tables_output_path: Path | None = None,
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

	return Step09ReportResult(
		markdown_path=markdown_path,
		quarto_path=quarto_path,
		references_path=references_path,
		appendix_tables_path=appendix_tables_path,
		summary_rows=len(tables.regional_temporal_comparison_summary),
		threshold_rows=len(tables.threshold_exceedance_probabilities),
		figure_count=len(figures.main) + len(figures.appendix),
	)


__all__ = [
	"Step09ReportResult",
	"ensure_references_bib",
	"write_appendix_tables",
	"run_step09_report",
]
