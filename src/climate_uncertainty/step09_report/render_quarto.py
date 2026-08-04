"""Render the Step 09 Quarto report from validated tables and figures."""

from __future__ import annotations

from pathlib import Path

from climate_uncertainty.step09_report.collect_figures import ReportFigures, collect_figures
from climate_uncertainty.step09_report.collect_tables import ReportTables, collect_tables
from climate_uncertainty.step09_report.render_markdown import REPORT_TITLE, build_markdown_report


def build_quarto_report(
	project_root: Path,
	*,
	tables: ReportTables | None = None,
	figures: ReportFigures | None = None,
) -> str:
	"""Build Quarto document content with YAML header and markdown body."""
	root = project_root.resolve()
	tbl = tables if tables is not None else collect_tables(root)
	fig = figures if figures is not None else collect_figures(root)

	body = build_markdown_report(root, tables=tbl, figures=fig, include_title=False)
	front_matter = "\n".join(
		[
			"---",
			f"title: {REPORT_TITLE}",
			"format: html",
			"bibliography: references.bib",
			"---",
		]
	)
	return f"{front_matter}\n\n{body}"


def write_quarto_report(
	project_root: Path,
	*,
	output_path: Path | None = None,
	tables: ReportTables | None = None,
	figures: ReportFigures | None = None,
) -> Path:
	"""Render and write report/seminar_report.qmd."""
	root = project_root.resolve()
	target = output_path.resolve() if output_path else root / "report" / "seminar_report.qmd"

	target.parent.mkdir(parents=True, exist_ok=True)
	content = build_quarto_report(root, tables=tables, figures=figures)
	target.write_text(content, encoding="utf-8")
	return target


__all__ = ["build_quarto_report", "write_quarto_report"]
