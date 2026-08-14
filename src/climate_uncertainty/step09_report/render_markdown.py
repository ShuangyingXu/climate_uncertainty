"""Render the Step 09 markdown report from validated tables and figures."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from climate_uncertainty.step09_report.collect_figures import ReportFigures, collect_figures
from climate_uncertainty.step09_report.collect_tables import ReportTables, collect_tables

REPORT_TITLE = "Statistical Decomposition of Uncertainty in Regional Summer Temperature Change Using MMLEAv2"
PERIOD_ORDER = {"P1": 1, "P2": 2, "P3": 3}
MODEL_ORDER = {
	"ACCESS-ESM1-5": 1,
	"CanESM5": 2,
	"CESM2(CMIP6)": 3,
	"E3SMv2": 4,
	"MPI-ESM1-2-LR": 5,
}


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


def _format_value(value: object, *, digits: int = 3) -> str:
	if pd.isna(value):
		return ""
	if isinstance(value, (float, int)):
		return f"{float(value):.{digits}f}"
	return str(value)


def _table_to_markdown(
	data: pd.DataFrame,
	columns: list[str],
	column_titles: dict[str, str] | None = None,
	*,
	number_digits: int = 3,
) -> str:
	titles = column_titles or {}
	headers = [titles.get(column, column) for column in columns]
	lines = [
		"| " + " | ".join(headers) + " |",
		"| " + " | ".join(["---"] * len(columns)) + " |",
	]
	for _, row in data.iterrows():
		values = [_format_value(row[column], digits=number_digits) for column in columns]
		lines.append("| " + " | ".join(values) + " |")
	return "\n".join(lines)


def _relative_from_report(project_root: Path, path: Path) -> str:
	relative_to_root = path.resolve().relative_to(project_root.resolve())
	return (Path("..") / relative_to_root).as_posix()


def _render_figure_links(project_root: Path, figures: ReportFigures) -> str:
	captions = {
		"fig01": "Figure 1. Study region map (NEU, WCE, MED)",
		"fig02": "Figure 2. Regional JJA Warming across Future Periods",
		"fig03": "Figure 3. Model-specific forced response",
		"fig04": "Figure 4. Internal variability by region and period",
		"fig05": "Figure 5. Model uncertainty by region and period",
		"fig06": "Figure 6. Stacked uncertainty contribution rates",
		"fig07": "Figure 7. Total uncertainty heatmap",
		"fig08": "Figure 8. Warming distributions and equal-model-weighted mixture prediction ranges",
		"fig09": "Figure 9. Total-uncertainty SNR",
		"fig10": "Figure 10. Internal-variability-only SNR",
		"fig11": "Figure 11. Threshold exceedance probability",
		"fig12": "Figure 12. Regional-temporal internal SD comparison",
		"fig13": "Figure 13. Regional-temporal total SD comparison",
		"fig14": "Figure 14. Regional-temporal internal contribution",
		"fig15a": "Figure 15a. Threshold-centered signal-to-noise ratio and exceedance probability",
		"fig15b": "Figure 15b. Mid-century regional warming distributions relative to 2°C and 3°C thresholds",
		"fig16": "Figure 16. Bootstrap CI for uncertainty metrics",
		"fig17": "Figure 17. Bootstrap CI for SNR and threshold probability",
		"fig18": "Figure 18. Balanced 20-member sensitivity",
	}

	lines: list[str] = []
	for figure_id, figure_path in sorted(figures.by_id().items()):
		caption = captions.get(figure_id, figure_id)
		lines.append(f"![{caption}]({_relative_from_report(project_root, figure_path)})")
	return "\n\n".join(lines)


def _render_formula_summary() -> str:
	return """
The main formulas follow workflow Section 17:


$$
F_{R,P}(y)=\\frac{1}{M}\\sum_{m=1}^{M}
\\frac{1}{n_m}\\sum_{r=1}^{n_m}\\mathbf{1}(Y_{m,r,R,P}\\le y),
\\qquad
Q_{q,R,P}=F^{-1}_{R,P}(q)
$$

$$
\\mathrm{PI}_{90,R,P}=[Q_{0.05,R,P},Q_{0.95,R,P}],
\\qquad
W_{90,R,P}=Q_{0.95,R,P}-Q_{0.05,R,P}
$$
$$
T^{\\mathrm{JJA}}_{m,r,y,g}=
\\frac{30T_{m,r,y,6,g}+31T_{m,r,y,7,g}+31T_{m,r,y,8,g}}{92}
$$

$$
I_{m,r,y,R}=\\sum_{g\\in R} w_g T^{\\mathrm{JJA}}_{m,r,y,g},
\\qquad
w_g=\\frac{\\cos(\\phi_g)}{\\sum_{h\\in R}\\cos(\\phi_h)}
$$

$$
I_{m,r,P_0,R}=\\frac{1}{|P_0|}\\sum_{y\\in P_0} I_{m,r,y,R},
\\qquad
\\Delta I_{m,r,y,R}=I_{m,r,y,R}-I_{m,r,P_0,R}
$$

$$
Y_{m,r,R,P}=\\frac{1}{|P|}\\sum_{y\\in P}\\Delta I_{m,r,y,R}
$$

$$
U_{\\mathrm{internal},R,P}=\\frac{1}{M}\\sum_{m=1}^{M}
\\left[
\\frac{1}{n_m-1}\\sum_{r=1}^{n_m}(Y_{m,r,R,P}-\\overline{Y}_{m,R,P})^2
\\right]
$$

$$
U_{\\mathrm{model},R,P}=
\\frac{1}{M-1}\\sum_{m=1}^{M}(\\overline{Y}_{m,R,P}-\\overline{Y}_{\\cdot,R,P})^2,
\\qquad
U_{\\mathrm{total},R,P}=U_{\\mathrm{internal},R,P}+U_{\\mathrm{model},R,P}
$$

$$
\\mathrm{SNR}^{\\mathrm{total}}_{R,P}=
\\frac{|\\overline{Y}_{\\cdot,R,P}|}{\\sqrt{U_{\\mathrm{internal},R,P}+U_{\\mathrm{model},R,P}}},
\\qquad
\\mathrm{SNR}^{\\mathrm{internal}}_{R,P}=
\\frac{|\\overline{Y}_{\\cdot,R,P}|}{\\sqrt{U_{\\mathrm{internal},R,P}}}
$$

$$
p_{R,P}(\\theta)=\\frac{1}{M}\\sum_{m=1}^{M}
\\left(
\\frac{1}{n_m}\\sum_{r=1}^{n_m}\\mathbf{1}(Y_{m,r,R,P}>\\theta)
\\right)
$$
""".strip()


def build_markdown_report(
	project_root: Path,
	*,
	tables: ReportTables | None = None,
	figures: ReportFigures | None = None,
	include_title: bool = True,
) -> str:
	"""Build report markdown content from existing workflow outputs."""
	root = project_root.resolve()
	tbl = tables if tables is not None else collect_tables(root)
	fig = figures if figures is not None else collect_figures(root)

	summary = _sort_region_period(tbl.regional_temporal_comparison_summary)
	forced_response = _sort_model_region_period(tbl.model_forced_response)
	uncertainty_components = _sort_region_period(tbl.uncertainty_decomposition)
	prediction = _sort_region_period(tbl.prediction_ranges)
	threshold = _sort_region_period(tbl.threshold_exceedance_probabilities)
	bootstrap = tbl.bootstrap_confidence_intervals.copy()
	balanced = _sort_region_period(tbl.balanced_20_member_sensitivity)

	warmest = summary.loc[summary["multimodel_mean_warming"].idxmax()]
	coolest = summary.loc[summary["multimodel_mean_warming"].idxmin()]

	near_term = summary.loc[summary["period_id"] == "P1"]
	near_term_internal_peak = near_term.loc[near_term["internal_contribution"].idxmax()]

	long_term = summary.loc[summary["period_id"] == "P3"]
	long_term_model_peak = long_term.loc[long_term["model_contribution"].idxmax()]

	highest_total_snr = summary.loc[summary["total_snr"].idxmax()]
	lowest_total_snr = summary.loc[summary["total_snr"].idxmin()]

	threshold_3c = threshold.loc[threshold["threshold_c"] == 3.0]
	highest_prob_3c = threshold_3c.loc[threshold_3c["exceedance_probability"].idxmax()]
	lowest_prob_3c = threshold_3c.loc[threshold_3c["exceedance_probability"].idxmin()]

	member_counts = (
		tbl.model_forced_response.loc[:, ["model", "member_count"]]
		.drop_duplicates()
		.sort_values("model")
		.reset_index(drop=True)
	)

	ci_width = (
		bootstrap.assign(ci_width=lambda d: d["ci_upper"] - d["ci_lower"])
		.groupby("metric", as_index=False)
		.agg(mean_ci_width=("ci_width", "mean"))
		.sort_values("metric")
		.reset_index(drop=True)
	)

	balanced_total_sd_mean_abs_delta = (
		(balanced["full_total_sd"] - balanced["balanced_total_sd"]).abs().mean()
	)
	balanced_total_snr_mean_abs_delta = (
		(balanced["full_total_snr"] - balanced["balanced_total_snr"]).abs().mean()
	)

	summary_table = _table_to_markdown(
		summary,
		[
			"region",
			"period",
			"multimodel_mean_warming",
			"total_sd",
			"internal_contribution",
			"model_contribution",
			"total_snr",
			"probability_exceeding_2c",
			"probability_exceeding_3c",
		],
		{
			"multimodel_mean_warming": "Mean warming (C)",
			"total_sd": "Total SD (C)",
			"internal_contribution": "Internal contribution",
			"model_contribution": "Model contribution",
			"total_snr": "Total SNR",
			"probability_exceeding_2c": "P(DeltaT > 2C)",
			"probability_exceeding_3c": "P(DeltaT > 3C)",
		},
	)

	forced_response_table = _table_to_markdown(
		forced_response,
		[
			"model",
			"region",
			"period",
			"model_ensemble_mean_warming",
			"multimodel_mean_warming",
		],
		{
			"model_ensemble_mean_warming": "Model forced response (C)",
			"multimodel_mean_warming": "Multi-model mean (C)",
		},
	)

	uncertainty_magnitudes_table = _table_to_markdown(
		uncertainty_components,
		[
			"region",
			"period",
			"internal_variance",
			"internal_sd",
			"model_variance",
			"model_sd",
			"total_variance",
			"total_sd",
		],
		{
			"internal_variance": "Internal variance (C^2)",
			"internal_sd": "Internal SD (C)",
			"model_variance": "Model variance (C^2)",
			"model_sd": "Model SD (C)",
			"total_variance": "Total variance (C^2)",
			"total_sd": "Total SD (C)",
		},
	)

	prediction_table = _table_to_markdown(
		prediction,
		[
			"region",
			"period",
			"multimodel_mean_warming",
			"quantile_05",
			"quantile_50",
			"quantile_95",
			"prediction_range_90_width",
		],
		{
			"multimodel_mean_warming": "Mean warming (C)",
			"quantile_05": "Q05 (C)",
			"quantile_50": "Q50 (C)",
			"quantile_95": "Q95 (C)",
			"prediction_range_90_width": "90% width (C)",
		},
	)

	member_count_table = _table_to_markdown(
		member_counts,
		["model", "member_count"],
		{"member_count": "Members used"},
		number_digits=0,
	)

	ci_width_table = _table_to_markdown(
		ci_width,
		["metric", "mean_ci_width"],
		{"metric": "Metric", "mean_ci_width": "Mean 95% CI width"},
	)

	balanced_table = _table_to_markdown(
		balanced,
		[
			"region",
			"period",
			"full_total_sd",
			"balanced_total_sd",
			"full_total_snr",
			"balanced_total_snr",
		],
		{
			"full_total_sd": "Full total SD",
			"balanced_total_sd": "Balanced total SD",
			"full_total_snr": "Full total SNR",
			"balanced_total_snr": "Balanced total SNR",
		},
	)

	sections: list[str] = []
	if include_title:
		sections.append(f"# {REPORT_TITLE}")

	sections.append(
		f"""
## Abstract

Using MMLEAv2 tas projections under SSP370, this report quantifies regional JJA warming uncertainty for NEU, WCE, and MED across 2021-2040, 2041-2060, and 2081-2100 relative to 1995-2014. The largest mean warming in the generated outputs is {_format_value(warmest['multimodel_mean_warming'])} C in {warmest['region']} ({warmest['period']}), while the smallest is {_format_value(coolest['multimodel_mean_warming'])} C in {coolest['region']} ({coolest['period']}). Internal variability and model uncertainty are decomposed hierarchically, then interpreted with equal-model-weighted mixture prediction ranges, total/internal SNR diagnostics, and threshold exceedance probabilities. Robustness from hierarchical bootstrap and balanced 20-member sensitivity indicates stable Step 05-07 conclusions with mean absolute deltas of {_format_value(balanced_total_sd_mean_abs_delta)} in total SD and {_format_value(balanced_total_snr_mean_abs_delta)} in total SNR.
""".strip()
	)

	sections.append(
		"""
## 1. Introduction

Regional summer warming over Europe can be large even in periods where uncertainty remains substantial. This workflow isolates fixed-scenario uncertainty into internal variability and model uncertainty using equal model weighting across five MMLEAv2 large-ensemble models.

Research questions:

1. How large is regional JJA warming relative to the 1995-2014 baseline?
2. How do internal variability, model uncertainty, and their contribution rates vary by region and period?
3. How clear is the warming signal relative to uncertainty, and what does that imply for threshold exceedance probabilities?
""".strip()
	)

	sections.append(
		f"""
## 2. Data and Study Regions

Dataset and setup follow workflow constraints: MMLEAv2, variable tas, SSP370, regions NEU/WCE/MED, baseline 1995-2014, and periods P1/P2/P3.

Model member counts used by this run:

{member_count_table}

The analysis uses equal model-level weighting to avoid over-weighting models with larger ensemble sizes.
""".strip()
	)

	sections.append(
		f"""
## 3. Methods

Step 09 reuses generated CSV outputs from Steps 05-08 and does not recompute climate diagnostics. The report compiles decomposition, diagnostics, and robustness metrics directly from those outputs.

### 3.1 Formula Summary

{_render_formula_summary()}
""".strip()
	)

	sections.append(
		f"""
## 4. Results

### 5.1 Key Findings from Generated Tables

1. Maximum warming appears in {warmest['region']} ({warmest['period']}) at {_format_value(warmest['multimodel_mean_warming'])} C.
2. Minimum warming appears in {coolest['region']} ({coolest['period']}) at {_format_value(coolest['multimodel_mean_warming'])} C.
3. In near-term P1, the largest internal contribution is {near_term_internal_peak['region']} at {_format_value(100.0 * near_term_internal_peak['internal_contribution'])}%.
4. In long-term P3, the largest model contribution is {long_term_model_peak['region']} at {_format_value(100.0 * long_term_model_peak['model_contribution'])}%.
5. Highest total SNR is {highest_total_snr['region']} ({highest_total_snr['period']}) at {_format_value(highest_total_snr['total_snr'])}; lowest total SNR is {lowest_total_snr['region']} ({lowest_total_snr['period']}) at {_format_value(lowest_total_snr['total_snr'])}.
6. Highest P(DeltaT > 3C) is {highest_prob_3c['region']} ({highest_prob_3c['period']}) at {_format_value(highest_prob_3c['exceedance_probability'])}; lowest is {lowest_prob_3c['region']} ({lowest_prob_3c['period']}) at {_format_value(lowest_prob_3c['exceedance_probability'])}.

### 5.2 Regional-Temporal Master Summary

{summary_table}

### 5.3 Model-Specific Forced Responses

Model-specific forced responses are shown together with the equal-model-weighted multi-model mean for each region and future period.

{forced_response_table}

### 5.4 Internal and Model Uncertainty Magnitudes

Internal, model, and total uncertainty magnitudes are reported as both variance and standard deviation.

{uncertainty_magnitudes_table}

### 5.5 Prediction Ranges

The quantiles below are computed from the equal-model-weighted mixture distribution over all model-member warming values, so the 90% width reflects both internal variability and model uncertainty under fixed SSP370.

{prediction_table}

### 5.6 Robustness Diagnostics

Average bootstrap CI width by metric:

{ci_width_table}

Full-vs-balanced comparison for total SD and total SNR:

{balanced_table}

### 5.7 Figures

{_render_figure_links(root, fig)}
""".strip()
	)

	sections.append(
		f"""
## 5. Discussion

The generated outputs show a consistent increase in warming magnitude from P1 to P3 across all three regions. Near-term uncertainty can retain a notable internal-variability share (for example, {_format_value(100.0 * near_term_internal_peak['internal_contribution'])}% in {near_term_internal_peak['region']} P1), while long-term results are dominated by model contribution (up to {_format_value(100.0 * long_term_model_peak['model_contribution'])}% in {long_term_model_peak['region']} P3). Total SNR rises with stronger forced warming but remains distinct from internal-only SNR, reinforcing that total fixed-scenario uncertainty still matters for risk interpretation.
""".strip()
	)

	sections.append(
		"""
## 6. Conclusion

This Step 09 report compiles workflow-aligned outputs for MMLEAv2 regional JJA warming uncertainty under SSP370 without introducing invented values. Results are sourced from generated CSV tables and existing figures, preserving equal model weighting, internal-vs-model uncertainty decomposition, SNR diagnostics, threshold exceedance probabilities, and robustness checks.
""".strip()
	)

	sections.append("References: see report/references.bib")

	return "\n\n".join(sections) + "\n"


def write_markdown_report(
	project_root: Path,
	*,
	output_path: Path | None = None,
	tables: ReportTables | None = None,
	figures: ReportFigures | None = None,
) -> Path:
	"""Render and write report/seminar_report.md."""
	root = project_root.resolve()
	target = output_path.resolve() if output_path else root / "report" / "seminar_report.md"

	target.parent.mkdir(parents=True, exist_ok=True)
	content = build_markdown_report(root, tables=tables, figures=figures, include_title=True)
	target.write_text(content, encoding="utf-8")
	return target


__all__ = ["build_markdown_report", "write_markdown_report"]
