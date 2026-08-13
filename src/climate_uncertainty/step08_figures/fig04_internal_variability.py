"""Figure 04: Internal variability (SD) by region and period."""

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
	sort_region_period,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot internal variability as standard deviation in °C."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.internal_variability)

	x = np.arange(len(REGION_ORDER)) * 0.80
	width = 0.14
	fig, axis = plt.subplots(figsize=(9.2, 6.2))

	for idx, period in enumerate(PERIOD_ORDER):
		series = (
			data.loc[data["period_id"].astype(str) == period]
			.set_index("region")
			.reindex(REGION_ORDER)["internal_sd"]
		)
		axis.bar(
			x + (idx - 1) * width,
			series,
			width=width,
			label=PERIOD_LABELS[period],
			color=PERIOD_COLORS[period],
		)

	axis.set_xticks(x, [f"{region}\n({inputs.region_names[region]})" for region in REGION_ORDER])
	axis.set_xlim(x[0] - 0.30, x[-1] + 0.30)
	axis.set_ylabel("Internal variability SD (°C)")
	axis.set_title("Figure 4. Internal Variability by Region and Period")
	handles, labels = axis.get_legend_handles_labels()
	fig.legend(handles, labels, title="Period", loc="lower center", ncol=max(1, len(labels)), frameon=True)
	fig.tight_layout(rect=(0.0, 0.10, 1.0, 1.0))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

