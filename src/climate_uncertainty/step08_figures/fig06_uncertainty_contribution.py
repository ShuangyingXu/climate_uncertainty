"""Figure 06: Stacked uncertainty contribution rates."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	PERIOD_LABELS,
	PERIOD_ORDER,
	REGION_ORDER,
	ensure_output_parent,
	scaled_fontsize,
	sort_region_period,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot internal/model contribution rates as stacked percentages."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.contribution_percent)

	fig, axes = plt.subplots(1, 3, figsize=(10.8, 5.8), sharey=True)
	x = np.arange(len(REGION_ORDER)) * 0.32

	for axis, period in zip(axes, PERIOD_ORDER):
		subset = (
			data.loc[data["period_id"].astype(str) == period]
			.set_index("region")
			.reindex(REGION_ORDER)
		)
		internal_pct = subset["internal_contribution_percent"]
		model_pct = subset["model_contribution_percent"]

		axis.bar(
			x,
			internal_pct,
			width=0.23,
			color="#E8DFC0",
			edgecolor="#FFFFFF",
			linewidth=1.0,
			label="Internal contribution",
		)
		axis.bar(
			x,
			model_pct,
			width=0.23,
			bottom=internal_pct,
			color="#A9A6AE",
			edgecolor="#FFFFFF",
			linewidth=1.0,
			label="Model contribution",
		)
		separator_y = internal_pct.to_numpy(dtype=float)
		valid = ~np.isnan(separator_y)
		axis.hlines(
			separator_y[valid],
			x[valid] - 0.115,
			x[valid] + 0.115,
			colors="#FFFFFF",
			linewidth=1.3,
			zorder=5,
		)
		axis.set_title(PERIOD_LABELS[period])
		axis.set_xticks(x, REGION_ORDER)
		axis.set_xlim(x[0] - 0.16, x[-1] + 0.16)
		axis.set_ylim(0, 100)

	axes[0].set_ylabel("Contribution to total uncertainty (%)")

	handles, labels = axes[0].get_legend_handles_labels()
	fig.legend(handles, labels, loc="lower center", ncol=2, frameon=True)
	fig.suptitle("Figure 6. Stacked Uncertainty Contribution Rates", fontsize=scaled_fontsize(14))
	fig.tight_layout(rect=(0, 0.08, 1, 0.94), w_pad=3.4)
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

