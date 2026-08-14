"""Figure 18: Balanced 20-member sensitivity analysis."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from climate_uncertainty.step08_figures.common import Step08Inputs
from climate_uncertainty.step08_figures.figure_style import (
	REGION_COLORS,
	REGION_ORDER,
	ensure_output_parent,
	scaled_fontsize,
)


def _scatter_one_to_one(
	axis: plt.Axes,
	data,
	full_col: str,
	balanced_col: str,
	title: str,
	scale: float = 1.0,
) -> None:
	x = scale * data[full_col]
	y = scale * data[balanced_col]

	for region in REGION_ORDER:
		subset = data.loc[data["region"] == region]
		axis.scatter(
			scale * subset[full_col],
			scale * subset[balanced_col],
			color=REGION_COLORS[region],
			edgecolor="#111827",
			linewidth=0.5,
			s=62,
			label=region,
		)

	min_val = min(float(x.min()), float(y.min()))
	max_val = max(float(x.max()), float(y.max()))
	margin = 0.05 * (max_val - min_val if max_val > min_val else 1.0)
	lo = min_val - margin
	hi = max_val + margin

	axis.plot([lo, hi], [lo, hi], linestyle="--", linewidth=1.2, color="#111827")
	axis.set_xlim(lo, hi)
	axis.set_ylim(lo, hi)
	axis.set_xlabel("Full-member estimate", fontsize=scaled_fontsize(11))
	axis.set_ylabel("Balanced 20-member estimate", fontsize=scaled_fontsize(11))
	axis.set_title(title, fontsize=scaled_fontsize(11))
	axis.grid(True, linestyle=":", alpha=0.45)


def generate(inputs: Step08Inputs, output_path: Path) -> Path:
	"""Compare full-member and balanced-20 estimates across key metrics."""
	ensure_output_parent(output_path)
	data = inputs.balanced_20_member_sensitivity.copy()

	fig, axes = plt.subplots(2, 2, figsize=(12.8, 9.8))
	axes = axes.flatten()

	_scatter_one_to_one(
		axes[0],
		data,
		full_col="full_internal_sd",
		balanced_col="balanced_internal_sd",
		title="Internal SD (°C)",
		scale=1.0,
	)
	_scatter_one_to_one(
		axes[1],
		data,
		full_col="full_total_sd",
		balanced_col="balanced_total_sd",
		title="Total SD (°C)",
		scale=1.0,
	)
	_scatter_one_to_one(
		axes[2],
		data,
		full_col="full_internal_contribution",
		balanced_col="balanced_internal_contribution",
		title="Internal contribution (%)",
		scale=100.0,
	)
	_scatter_one_to_one(
		axes[3],
		data,
		full_col="full_total_snr",
		balanced_col="balanced_total_snr",
		title="Total SNR (unitless)",
		scale=1.0,
	)

	# Keep y-axis labels only on the left column.
	axes[1].set_ylabel("")
	axes[3].set_ylabel("")

	# Remove top-row x-axis labels to reduce label duplication.
	axes[0].set_xlabel("")
	axes[1].set_xlabel("")

	# Enforce identical y-label anchor for the left-column subplots.
	for axis in (axes[0], axes[2]):
		axis.yaxis.set_label_coords(-0.14, 0.5)

	handles, labels = axes[0].get_legend_handles_labels()
	fig.legend(handles, labels, loc="lower center", ncol=4, frameon=True, title="Region")
	fig.suptitle("Figure 18. Balanced 20-Member Sensitivity Analysis", fontsize=scaled_fontsize(14))
	fig.tight_layout(rect=(0, 0.06, 1, 0.95))
	suptitle = getattr(fig, "_suptitle", None)
	if suptitle is not None:
		suptitle.set_text("")
	fig.savefig(output_path, bbox_inches="tight")
	plt.close(fig)
	return output_path

