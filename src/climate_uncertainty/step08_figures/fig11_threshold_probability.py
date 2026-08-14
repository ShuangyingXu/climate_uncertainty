"""Figure 11: Threshold exceedance probability heatmaps."""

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
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot exceedance probabilities for 2°C and 3°C thresholds."""
	ensure_output_parent(output_path)
	data = inputs.threshold_exceedance_probabilities.copy()
	data["threshold_c"] = data["threshold_c"].astype(float)
	data["exceedance_percent"] = 100.0 * data["exceedance_probability"]

	fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.4), sharey=True)

	for axis, threshold in zip(axes, (2.0, 3.0)):
		subset = data.loc[data["threshold_c"] == threshold].copy()
		pivot = (
			subset.pivot_table(
				index="region",
				columns="period_id",
				values="exceedance_percent",
				aggfunc="first",
			)
			.reindex(index=REGION_ORDER, columns=PERIOD_ORDER)
		)

		mesh = axis.imshow(pivot.values, cmap="PuBuGn", aspect="auto", vmin=0.0, vmax=100.0)
		axis.set_title(f"P(ΔT > {int(threshold)}°C)")
		axis.set_xticks(np.arange(len(PERIOD_ORDER)), [PERIOD_LABELS[p] for p in PERIOD_ORDER])
		axis.set_yticks(np.arange(len(REGION_ORDER)), REGION_ORDER)

		for i in range(len(REGION_ORDER)):
			for j in range(len(PERIOD_ORDER)):
				value = float(pivot.iloc[i, j])
				rgba = mesh.cmap(mesh.norm(value))
				luminance = 0.2126 * rgba[0] + 0.7152 * rgba[1] + 0.0722 * rgba[2]
				text_color = "white" if luminance < 0.5 else "#111827"
				axis.text(
					j,
					i,
					f"{value:.1f}%",
					ha="center",
					va="center",
					color=text_color,
					fontsize=scaled_fontsize(9),
				)

	fig.subplots_adjust(left=0.08, right=0.88, bottom=0.1, top=0.84, wspace=0.2)
	cax = fig.add_axes([0.90, 0.18, 0.02, 0.62])
	colorbar = fig.colorbar(mesh, cax=cax)
	colorbar.set_label("Exceedance probability (%)")
	fig.suptitle(
		"Figure 11. Threshold Exceedance Probability",
		fontsize=scaled_fontsize(14),
		y=0.98,
	)
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

