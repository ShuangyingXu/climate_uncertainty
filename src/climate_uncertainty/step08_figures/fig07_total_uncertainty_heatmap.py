"""Figure 07: Total uncertainty heatmap."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

from climate_uncertainty.step08_figures.common import Step08Inputs, save_figure_without_titles
from climate_uncertainty.step08_figures.figure_style import (
	PERIOD_LABELS,
	PERIOD_ORDER,
	REGION_ORDER,
	ensure_output_parent,
	scaled_fontsize,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot total uncertainty (SD) as region-period heatmap."""
	ensure_output_parent(output_path)
	data = inputs.uncertainty_decomposition.copy()
	data["region"] = data["region"].astype(str)
	data["period_id"] = data["period_id"].astype(str)

	pivot = (
		data.pivot_table(index="region", columns="period_id", values="total_sd", aggfunc="first")
		.reindex(index=REGION_ORDER, columns=PERIOD_ORDER)
	)

	fig, axis = plt.subplots(figsize=(6.2, 5.6))
	muted_warm = LinearSegmentedColormap.from_list(
		"muted_warm",
		["#f8f4ea", "#edd8bc", "#d9b188", "#bc7f62"],
	)
	mesh = axis.imshow(pivot.values, cmap=muted_warm, aspect="auto")

	axis.set_xticks(np.arange(len(PERIOD_ORDER)), [PERIOD_LABELS[p] for p in PERIOD_ORDER])
	axis.set_yticks(np.arange(len(REGION_ORDER)), REGION_ORDER)

	for i in range(len(REGION_ORDER)):
		for j in range(len(PERIOD_ORDER)):
			value = pivot.iloc[i, j]
			text_color = "#ffffff" if (i == 0 and j == len(PERIOD_ORDER) - 1) else "#111827"
			axis.text(
				j,
				i,
				f"{value:.2f}",
				ha="center",
				va="center",
				color=text_color,
				fontsize=scaled_fontsize(9),
			)

	cbar = fig.colorbar(mesh, ax=axis)
	cbar.set_label("Total uncertainty SD (°C)", labelpad=16)
	axis.set_title("Total uncertainty SD by region and period", pad=10)
	fig.suptitle("Figure 7. Total Uncertainty Heatmap", y=0.99)
	fig.tight_layout(rect=(0, 0, 1, 0.93))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

