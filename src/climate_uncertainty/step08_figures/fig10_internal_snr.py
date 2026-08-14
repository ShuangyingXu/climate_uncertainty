"""Figure 10: Internal-variability-only SNR by region and period."""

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
	"""Plot internal-only SNR (unitless) with region-period grouping."""
	ensure_output_parent(output_path)
	data = sort_region_period(inputs.signal_to_noise_ratios)

	x = np.arange(len(REGION_ORDER)) * 0.80
	width = 0.14
	fig, axis = plt.subplots(figsize=(9.2, 6.2))

	for idx, period in enumerate(PERIOD_ORDER):
		series = (
			data.loc[data["period_id"].astype(str) == period]
			.set_index("region")
			.reindex(REGION_ORDER)["internal_snr"]
		)
		axis.bar(
			x + (idx - 1) * width,
			series,
			width=width,
			color=PERIOD_COLORS[period],
			label=PERIOD_LABELS[period],
		)

	axis.axhline(1.0, color="#111827", linestyle="--", linewidth=1.2, label="SNR = 1")
	axis.set_xticks(x, [f"{region}\n({inputs.region_names[region]})" for region in REGION_ORDER])
	axis.set_xlim(x[0] - 0.30, x[-1] + 0.30)
	axis.set_ylabel("Internal-variability-only SNR (unitless)", fontsize=scaled_fontsize(12), labelpad=12)
	axis.set_title("Figure 10. Internal-Variability-Only SNR")
	handles, labels = axis.get_legend_handles_labels()
	fig.legend(
		handles,
		labels,
		loc="lower center",
		bbox_to_anchor=(0.5, 0.04),
		ncol=max(1, len(labels)),
		frameon=True,
	)
	fig.tight_layout(rect=(0.0, 0.10, 1.0, 1.0))
	save_figure_without_titles(fig, output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

