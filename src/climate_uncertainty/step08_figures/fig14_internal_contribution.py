"""Figure 14: Regional and temporal comparison of internal contribution rate."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	PERIOD_LABELS,
	PERIOD_ORDER,
	REGION_COLORS,
	REGION_ORDER,
	ensure_output_parent,
	sort_region_period,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot internal contribution trajectories in percent."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.regional_temporal_summary)
	x = np.arange(len(PERIOD_ORDER))

	fig, axis = plt.subplots(figsize=(10.8, 6.0))
	for region in REGION_ORDER:
		subset = (
			data.loc[data["region"].astype(str) == region]
			.set_index("period_id")
			.reindex(PERIOD_ORDER)
		)
		axis.plot(
			x,
			100.0 * subset["internal_contribution"],
			marker="o",
			linewidth=2.0,
			color=REGION_COLORS[region],
			label=f"{region} ({inputs.region_names[region]})",
		)

	axis.set_xticks(x, [PERIOD_LABELS[p] for p in PERIOD_ORDER])
	axis.set_ylabel("Internal contribution to total\nuncertainty (%)")
	axis.set_title("Figure 14. Regional and Temporal Comparison of Internal Contribution")
	handles, labels = axis.get_legend_handles_labels()
	fig.legend(handles, labels, loc="lower center", ncol=max(1, len(labels)), frameon=True)
	fig.tight_layout(rect=(0.0, 0.10, 1.0, 1.0))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

