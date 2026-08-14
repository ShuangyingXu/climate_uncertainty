"""Figure 03: Model-specific forced response by region and period."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	MODEL_ORDER,
	PERIOD_COLORS,
	PERIOD_LABELS,
	PERIOD_ORDER,
	REGION_ORDER,
	ensure_output_parent,
	scaled_fontsize,
	sort_region_period,
)


def _format_model_tick_label(model_name: str) -> str:
	"""Format long model names onto two lines for horizontal x-axis ticks."""
	text = str(model_name)
	if len(text) <= 10:
		return text

	if "(" in text:
		return text.replace("(", "\n(", 1)

	if "-" in text:
		head, tail = text.split("-", 1)
		return f"{head}-\n{tail}"

	midpoint = len(text) // 2
	return f"{text[:midpoint]}\n{text[midpoint:]}"


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot model-level forced warming estimates for all regions and periods."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.model_forced_response)

	x = np.arange(len(MODEL_ORDER))
	tick_labels = [_format_model_tick_label(model) for model in MODEL_ORDER]
	width = 0.24
	fig, axes = plt.subplots(1, len(REGION_ORDER), figsize=(16.0, 5.4), sharey=True)
	axes = np.atleast_1d(axes)

	for axis, region in zip(axes, REGION_ORDER):
		region_data = data.loc[data["region"] == region].copy()
		region_data["period_id"] = region_data["period_id"].astype(str)

		for idx, period in enumerate(PERIOD_ORDER):
			series = (
				region_data.loc[region_data["period_id"] == period]
				.set_index("model")
				.reindex(MODEL_ORDER)["model_ensemble_mean_warming"]
			)
			axis.bar(
				x + (idx - 1) * width,
				series,
				width=width,
				color=PERIOD_COLORS[period],
				label=PERIOD_LABELS[period],
				alpha=0.9,
			)

		axis.set_title(
			f"{region} ({inputs.region_names[region]})",
			fontsize=scaled_fontsize(12.5),
		)
		axis.set_xticks(x, tick_labels, rotation=0, ha="center")
		axis.tick_params(axis="x", labelsize=scaled_fontsize(7))

	axes[0].set_ylabel("Model forced-response warming (°C)", fontsize=scaled_fontsize(10.5))

	handles, labels = axes[0].get_legend_handles_labels()
	fig.legend(handles, labels, loc="lower center", ncol=3, frameon=True)
	fig.suptitle("Figure 3. Model-Specific Forced Response", fontsize=14)
	fig.tight_layout(rect=(0, 0.08, 1, 0.94))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

