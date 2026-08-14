"""Figure 08: Warming distributions and equal-model-weighted mixture 90% ranges."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	PERIOD_COLORS,
	PERIOD_LABELS,
	PERIOD_ORDER,
	REGION_ORDER,
	ensure_output_parent,
	scaled_fontsize,
	sort_region_period,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Draw equal-model-weighted mixture 5-95% prediction ranges in °C."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.prediction_ranges)
	full_range = (
		inputs.period_mean_regional_warming.groupby(["region", "period_id"], as_index=False)[
			"period_mean_jja_warming"
		]
		.agg(full_min="min", full_max="max")
	)

	fig, axes = plt.subplots(1, len(REGION_ORDER), figsize=(13.2, 5.2), sharex=True, sharey=True)
	axes = np.atleast_1d(axes)

	for axis, region in zip(axes, REGION_ORDER):
		subset = (
			data.loc[data["region"].astype(str) == region]
			.set_index("period_id")
			.reindex(PERIOD_ORDER)
		)
		full_subset = (
			full_range.loc[full_range["region"].astype(str) == region]
			.set_index("period_id")
			.reindex(PERIOD_ORDER)
		)
		y = np.arange(len(PERIOD_ORDER))

		for idx, period in enumerate(PERIOD_ORDER):
			full_min = full_subset.loc[period, "full_min"]
			full_max = full_subset.loc[period, "full_max"]
			q05 = subset.loc[period, "quantile_05"]
			q50 = subset.loc[period, "quantile_50"]
			q95 = subset.loc[period, "quantile_95"]
			mean = subset.loc[period, "multimodel_mean_warming"]

			axis.plot([full_min, full_max], [idx, idx], color=PERIOD_COLORS[period], linewidth=1.2, alpha=0.9)
			axis.plot([q05, q95], [idx, idx], color=PERIOD_COLORS[period], linewidth=4.5, alpha=0.8)
			axis.plot([q50, q50], [idx - 0.12, idx + 0.12], color="#111827", linewidth=2.0, zorder=4)
			axis.scatter(
				mean,
				idx,
				color="#ffffff",
				edgecolor="#111827",
				linewidth=0.8,
				marker="D",
				s=60,
				zorder=4,
			)

		axis.set_yticks(y, [PERIOD_LABELS[p] for p in PERIOD_ORDER])
		axis.set_xlabel("Regional JJA warming (°C)", fontsize=scaled_fontsize(9))
		axis.set_title(
			f"{region} ({inputs.region_names[region]})",
			fontsize=scaled_fontsize(12.5),
		)

	legend_handles = [
		plt.Line2D([0], [0], color="#4c78a8", linewidth=1.2, label="Full range (0%-100%)"),
		plt.Line2D(
			[0],
			[0],
			color="#4c78a8",
			linewidth=4,
			label="90% mixture range (5%-95%, equal-model-weighted)",
		),
		plt.Line2D(
			[0],
			[0],
			color="#111827",
			linestyle="-",
			label="Median (50%)",
			linewidth=2.0,
		),
		plt.Line2D(
			[0],
			[0],
			marker="D",
			markerfacecolor="#ffffff",
			markeredgecolor="#111827",
			markersize=6,
			linestyle="None",
			label="Multi-model mean",
		),
	]
	fig.legend(handles=legend_handles, loc="lower center", ncol=4, frameon=True)
	fig.suptitle(
		"Figure 8. Future-Period Warming Distributions and Equal-Model-Weighted Mixture 90% Prediction Ranges",
		fontsize=scaled_fontsize(14),
	)
	fig.tight_layout(rect=(0, 0.10, 1, 0.94))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

