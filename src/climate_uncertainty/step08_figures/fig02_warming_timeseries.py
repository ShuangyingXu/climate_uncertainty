"""Figure 02: Regional JJA warming trajectories across AR6 periods."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	MODEL_ORDER,
	PERIOD_LABELS,
	PERIOD_ORDER,
	REGION_ORDER,
	REGION_COLORS,
	ensure_output_parent,
	scaled_fontsize,
	sort_region_period,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot period-mean warming trajectories by model and multi-model mean."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.model_forced_response)

	x = np.arange(len(PERIOD_ORDER))
	fig, axes = plt.subplots(1, len(REGION_ORDER), figsize=(15.5, 5.2), sharex=True, sharey=True)
	axes = np.atleast_1d(axes)

	legend_handles = []
	legend_labels = []
	for axis, region in zip(axes, REGION_ORDER):
		region_data = data.loc[data["region"] == region].copy()
		region_data["period_id"] = region_data["period_id"].astype(str)

		for model in MODEL_ORDER:
			model_data = (
				region_data.loc[region_data["model"] == model]
				.set_index("period_id")
				.reindex(PERIOD_ORDER)
			)
			(line,) = axis.plot(
				x,
				model_data["model_ensemble_mean_warming"],
				color="#9ca3af",
				linewidth=1.2,
				alpha=0.8,
				zorder=1,
			)
			if region == REGION_ORDER[0] and model == MODEL_ORDER[0]:
				legend_handles.append(line)
				legend_labels.append("Model-specific forced response")

		mm = (
			region_data.loc[:, ["period_id", "multimodel_mean_warming"]]
			.drop_duplicates()
			.set_index("period_id")
			.reindex(PERIOD_ORDER)
		)
		(mm_line,) = axis.plot(
			x,
			mm["multimodel_mean_warming"],
			color=REGION_COLORS[region],
			linewidth=3.0,
			marker="o",
			markersize=5,
			zorder=3,
		)
		if region == REGION_ORDER[0]:
			legend_handles.append(mm_line)
			legend_labels.append("Multi-model mean")

		axis.set_title(
			f"{region} ({inputs.region_names[region]})",
			fontsize=scaled_fontsize(12.5),
		)
		axis.set_xticks(x, [PERIOD_LABELS[period] for period in PERIOD_ORDER], rotation=0)

	axes[0].set_ylabel(
		"Regional JJA warming\n(°C, vs 1995-2014)",
		fontsize=scaled_fontsize(10.5),
		labelpad=scaled_fontsize(10),
	)

	fig.suptitle("Figure 2. Regional JJA Warming across Future Periods", fontsize=14)
	fig.legend(legend_handles, legend_labels, loc="lower center", ncol=2, frameon=True)
	fig.tight_layout(rect=(0, 0.08, 1, 0.94))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

