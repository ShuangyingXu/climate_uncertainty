"""Figure 16: Bootstrap confidence intervals for uncertainty metrics."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs
from climate_uncertainty.step08_figures.figure_style import (
	ensure_output_parent,
	region_period_label,
	scaled_fontsize,
)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Plot bootstrap confidence intervals for uncertainty-related metrics."""
	ensure_output_parent(output_path)
	data = inputs.bootstrap_confidence_intervals.copy()

	metric_specs = [
		("internal_sd", "Internal SD (°C)", 1.0),
		("total_sd", "Total SD (°C)", 1.0),
		("internal_contribution", "Internal contribution (%)", 100.0),
		("model_contribution", "Model contribution (%)", 100.0),
	]

	fig, axes = plt.subplots(2, 2, figsize=(14.0, 10.0), sharex=True)
	axes = axes.flatten()

	for axis, (metric, title, scale) in zip(axes, metric_specs):
		subset = data.loc[data["metric"] == metric].copy().reset_index(drop=True)
		labels = region_period_label(subset)
		x = np.arange(len(subset))
		estimate = scale * subset["estimate"]
		lower = scale * subset["ci_lower"]
		upper = scale * subset["ci_upper"]

		err_low = np.maximum(estimate - lower, 0.0)
		err_high = np.maximum(upper - estimate, 0.0)

		axis.errorbar(
			x,
			estimate,
			yerr=[err_low, err_high],
			fmt="o",
			color="#1f77b4",
			ecolor="#4b5563",
			elinewidth=1.8,
			capsize=4,
			markersize=8,
			markeredgewidth=1.0,
		)
		axis.set_title(title, fontsize=scaled_fontsize(10))
		axis.set_xticks(x, labels, rotation=90, ha="center", va="top")
		axis.grid(True, linestyle=":", alpha=0.45)

	fig.suptitle(
		"Figure 16. Bootstrap Confidence Intervals for Uncertainty Metrics",
		fontsize=scaled_fontsize(14),
	)
	fig.tight_layout(rect=(0, 0, 1, 0.95))
	suptitle = getattr(fig, "_suptitle", None)
	if suptitle is not None:
		suptitle.set_text("")
	fig.savefig(output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

